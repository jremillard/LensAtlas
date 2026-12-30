# Camera module lens, 3 elements, 4.506 mm, f/3.5

- lens: US6560043B1/example-1
- source: US6560043B1
- example: Example 1 in text.md
- type: camera module lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.506
- f_number: 3.5
- half_field_deg: 27.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera module lens by Enplas Corporation from the patent "Image pickup lens system". It has 3
elements and 4 aspheric surfaces. The focal length is 4.506 mm at f/3.5, with a half field of 27.3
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
- Half field: 27.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | air | aperture plate |
| 2 | -3.936 | 1.5 | 1.52 / 56 | element 1, asphere |
| 3 | -1.954 | 0.23 | air |  |
| 4 | infinity | 1.2 | air | stop |
| 5 | -1.635 | 0.8 | 1.62 / 24 | element 2, asphere |
| 6 | -42.103 | 0.08 | air |  |
| 7 | 13.973 | 2.04 | 1.52 / 56 | element 3, asphere |
| 8 | -1.742 | 5.1608 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -17.96771 | -5.398394E-02 | 9.428768E-03 | -5.91703E-04 |
| 5 | -2.93599 | -1.027686E-01 | -1.128442E-02 | 0 |
| 7 | 0 | 3.532775E-03 | -5.881568E-04 | 0 |
| 8 | -1.753994 | -2.192258E-02 | 3.061948E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.506 | mm | 0.077 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 5.1608 | mm | 0.12 | printed | Example 1 in text.md |
| f_element1 | focal length of element 1 | surfaces 2 and 3 | 5.95 | mm | 0.095 | printed | Example 1 in text.md |
| f_element2 | focal length of element 2 | surfaces 5 and 6 | -2.76 | mm | 0.044 | printed | Example 1 in text.md |
| f_element3 | focal length of element 3 | surfaces 7 and 8 | 3.13 | mm | 0.05 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with two decimals only, so calculated focal lengths differ from the
  printed ones by up to 1.6 %. The expected values have wide tolerances for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
