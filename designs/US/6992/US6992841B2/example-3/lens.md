# Camera lens, 2 elements, 3.8 mm, f/2.85

- lens: US6992841B2/example-3
- source: US6992841B2
- example: Example 3 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.85
- half_field_deg: 29.85
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Imaging lens system". It has 2 elements and 4
aspheric surfaces. The focal length is 3.8 mm at f/2.85, with a half field of 29.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.874339 | 0.9 | 1.52692 / 56.2 | element 1, asphere |
| 2 | 1.10757 | 0.09 | air | asphere |
| 3 | infinity | 0.21 | air | stop |
| 4 | -1.04751 | 1.1 | 1.52692 / 56.2 | element 2, asphere |
| 5 | -1.16146 | 0 | air | asphere |
| 6 | infinity | 0.4 | 1.51825 / 64.2 | plate |
| 7 | infinity | 1.805 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0.153769 | -5.188658E-03 | -9.123322E-03 |
| 2 | 3.987563 | 1.629469E-02 | -2.269491E-01 |
| 4 | 0 | -2.189219E-01 | -2.241663E+00 |
| 5 | 0.3749068 | 1.780739E-03 | -1.419786E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.0152 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.805 | mm | 0.03 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 1 is printed as -5.188658 x 10^-2; 10^-3 is used, the size in the related examples
  1, 4 and 5: the light spot on the axis falls from 83 to 4 micrometers.
- The patent prints the curvatures; the radii here are calculated from them.
- The table was read by an AI from the text of the patent and traced before it was taken.
