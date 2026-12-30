# Collimator, 2 elements, 1 mm

- lens: US6061183A/example-3
- source: US6061183A
- example: Example 3 in text.md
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
apparatus using the same". It has 2 elements and 2 aspheric surfaces. The focal length is 1 mm, with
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
| 1 | -0.5519 | 0.3833 | 1.58252 | element 1, asphere |
| 2 | -1.0551 | 0.0333 | air | asphere |
| 3 | 2.4261 | 0.3 | 1.80331 | element 2 |
| 4 | -1.0687 | 1.254101 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.15877 | -1.9641E-01 | 1.6301E+00 | 5.3027E+00 | 5.2189E+00 |
| 2 | -0.39704 | 3.5172E-01 | 1.1277E+00 | 1.6964E+00 | -1.0936E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.006 | printed | Example 3 in text.md |
| f34 | focal length of the second lens | surfaces 3 to 4 | 0.9634 | mm | 0.006 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for a focal length of 1. The light source stands on the right; light is traced here
  from the side of the parallel beam, the order of the table.
- The k of the patent is 1 + K. Real rays up to the printed numerical aperture prove this.
- The patent prints Bf = 0.8933, measured with a thin glass plate (index 1.51) in front of the light
  source. The paraxial image without plate is at 1.2541. The difference of 0.361 is that of a plate
  of 0.0417 and 0.333 more, the same as in the other example of this kind; the text does not explain
  it.
- The table was read by an AI from the text of the patent and traced before it was taken.
