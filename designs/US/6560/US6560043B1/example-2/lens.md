# Camera module lens, 3 elements, 4.505 mm, f/3.5

- lens: US6560043B1/example-2
- source: US6560043B1
- example: Example 2 in text.md
- type: camera module lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.505
- f_number: 3.5
- half_field_deg: 26.65
- wavelength_um: 0.5876
- reading: AI

## Description

A camera module lens by Enplas Corporation from the patent "Image pickup lens system". It has 3
elements and 4 aspheric surfaces. The focal length is 4.505 mm at f/3.5, with a half field of 26.65
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | air | aperture plate |
| 2 | -4.109 | 1.5 | 1.49 / 58 | element 1, asphere |
| 3 | -1.927 | 0.23 | air |  |
| 4 | infinity | 1.2 | air | stop |
| 5 | -1.616 | 0.8 | 1.62 / 24 | element 2, asphere |
| 6 | -17.585 | 0.08 | air |  |
| 7 | 15.151 | 2.04 | 1.49 / 58 | element 3, asphere |
| 8 | -1.686 | 5.0366 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -14.88005 | -4.713769E-02 | 4.657617E-03 | -7.279503E-03 |
| 5 | -3.060141 | -1.089046E-01 | -8.247121E-03 | 0 |
| 7 | 0 | 4.334023E-03 | -7.377534E-04 | 0 |
| 8 | -1.511785 | -1.83015E-02 | 1.89708E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.505 | mm | 0.077 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 5.0366 | mm | 0.12 | printed | Example 2 in text.md |
| f_element1 | focal length of element 1 | surfaces 2 and 3 | 5.96 | mm | 0.095 | printed | Example 2 in text.md |
| f_element2 | focal length of element 2 | surfaces 5 and 6 | -2.93 | mm | 0.047 | printed | Example 2 in text.md |
| f_element3 | focal length of element 3 | surfaces 7 and 8 | 3.21 | mm | 0.051 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with two decimals only, so calculated focal lengths differ from the
  printed ones by up to 1.6 %. The expected values have wide tolerances for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
