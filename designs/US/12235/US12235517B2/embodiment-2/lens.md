# Camera lens, 4 elements, 18.89 mm, f/0.67

- lens: US12235517B2/embodiment-2
- source: US12235517B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.89
- f_number: 0.67
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Yejia Optical Technology from a patent on a large-aperture four-piece lens. It has
4 elements and 6 aspheric surfaces. The focal length is 18.89 mm at f/0.67, with a half field of 12
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.622 | 8.51 | 1.492 / 57.98 | element 1, asphere |
| 2 | -12.87 | 7.441 | air | asphere |
| 3 | -115.86 | 2.39 | 1.584 / 27.86 | element 2, asphere |
| 4 | 4.641 | 2.626 | air | asphere |
| 5 | 7.185 | 9.354 | 1.586 / 60.6 | element 3, asphere |
| 6 | -22.594 | 1.789 | air | asphere |
| 7 | 11.89 | 5.613 | 1.755 / 52.3 | element 4 |
| 8 | 20.294 | 3.115 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -7.17110872 | 3.56E-06 | -8.65E-08 | 2.83E-10 | -6.66E-13 | 0 |
| 2 | -5.588 | 2.36E-06 | -2.25E-08 | -8.74E-11 | 2.12E-13 | 0 |
| 3 | 9.36 | 7.44E-05 | -1.42E-06 | 1.14E-08 | -1.02E-10 | 4.73E-13 |
| 4 | -2.54 | 8.32E-05 | 5.47E-07 | -4.13E-08 | 2.43E-10 | 0 |
| 5 | -2.88 | 6.35E-05 | 1.04E-06 | -8.28E-09 | 0 | 0 |
| 6 | -25.4 | -2.22E-04 | 3.7E-06 | -1.79E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.89 | mm | 0.0756 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 3.12 | mm | 0.06 | printed | table 7 in text.md |
| f_e1 | focal length of element 1 |  | 21.1 | mm | 0.211 | printed | table 7 in text.md |
| f_e2 | focal length of element 2 |  | -7.51 | mm | 0.075 | printed | table 7 in text.md |
| f_e3 | focal length of element 3 |  | 10.49 | mm | 0.105 | printed | table 7 in text.md |
| f_e4 | focal length of element 4 |  | 29.41 | mm | 0.294 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent sets the object 25 m away; parallel light is used here.
- The face S7 cuts off the outer rays of the field, as the text says (vignetting 0.72 at the edge).
- The table was read by an AI from the text of the patent and traced before it was taken.
