# Collimator, 2 elements, 1 mm

- lens: US6236512B1/example-1
- source: US6236512B1
- example: Example 1 in text.md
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.5. The patent prints the
  numerical aperture, 0.25, and no F-number.
- Half field: 1.91 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.4508 | 0.2787 | 1.71222 | element 1 |
| 2 | -0.6179 | 0.05 | air |  |
| 3 | 1.2017 | 0.25 | 1.58252 | element 2, asphere |
| 4 | -1.3374 | 1.188777 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.02045 | -2.6792E-01 | -9.3375E-02 | -4.4527E-01 | 2.0907E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.006 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for a focal length of 1. The light source stands on the right; light is traced here
  from the side of the parallel beam, the order of the table.
- The k of the patent is 1 + K. Real rays up to the printed numerical aperture prove this.
- The patent prints Bf = 1.1612, measured with a thin glass plate (index 1.51) in front of the light
  source. The paraxial image without plate is at 1.1888; the difference fits a plate of 0.0417. The
  text says 0.417.
- The table was read by an AI from the text of the patent and traced before it was taken.
