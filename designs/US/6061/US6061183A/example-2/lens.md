# Collimator, 2 elements, 1 mm

- lens: US6061183A/example-2
- source: US6061183A
- example: Example 2 in text.md
- type: collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- half_field_deg: 1.91
- wavelength_um: 0.78
- reading: AI

## Description

A collimator by Fuji Photo Optical Co., Ltd. from the patent "Collimator lens and light-scanning
apparatus using the same". It has 2 elements and 1 aspheric surface. The focal length is 1 mm, with
a half field of 1.91 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.6. The patent prints the
  numerical aperture, 0.3, and no F-number.
- Half field: 1.91 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.6877 | 0.3135 | 1.58252 | element 1 |
| 2 | -1.7161 | 0.1235 | air | asphere |
| 3 | 3.0598 | 0.2833 | 1.80331 | element 2 |
| 4 | -0.8809 | 1.237863 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.02845 | 8.3482E-01 | 1.343E+00 | 3.6635E+00 | -7.2133E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.006 | printed | Example 2 in text.md |
| f34 | focal length of the second lens | surfaces 3 to 4 | 0.8839 | mm | 0.006 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for a focal length of 1. The light source stands on the right; light is traced here
  from the side of the parallel beam, the order of the table.
- The text prints k = 9.7155 x 10^1 and a_4 = 8.3482 x 10^1. The minus signs of the exponents are
  lost: with 9.7155 x 10^-1 and 8.3482 x 10^-1 real rays meet within 0.0003 up to the full aperture;
  as printed they do not pass the lens.
- The k of the patent is 1 + K. Real rays up to the printed numerical aperture prove this.
- The patent prints Bf = 1.2103, measured with a thin glass plate (index 1.51) in front of the light
  source. The paraxial image without plate is at 1.2379; the difference fits a plate of 0.0417. The
  text says 0.417.
- The table was read by an AI from the text of the patent and traced before it was taken.
