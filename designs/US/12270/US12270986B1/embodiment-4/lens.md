# Headset eyepiece, 7 elements, 14.42 mm

- lens: US12270986B1/embodiment-4
- source: US12270986B1
- example: Embodiment 4, in text.md
- type: headset eyepiece
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.42
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Shenzhen NED Optics Co., Ltd from the patent "Eyepiece optical system and
head-mounted display device". It has 7 elements and 13 conic surfaces. The focal length is 14.42 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: 4 mm diameter at the stop.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12 | air | pupil of the eye, stop |
| 2 | infinity | 3.519229 | 1.816 / 46.5692 | element 1 |
| 3 | -14.87849 | -0.04351009 | air | asphere |
| 4 | -13359.92 | 5.091264 | 1.7725 / 49.6135 | element 2, asphere |
| 5 | -220.8773 | 1.904114 | air | asphere |
| 6 | -9.924054 | 1.979959 | 1.66059 / 20.4012 | element 3, asphere |
| 7 | 380.5623 | 0.5033695 | air | asphere |
| 8 | -256.5127 | 1.873974 | 1.6328 / 23.3299 | element 4, asphere |
| 9 | 67.84433 | 0.4999981 | air | asphere |
| 10 | 17.19303 | 8.190154 | 1.72916 / 54.669 | element 5, asphere |
| 11 | -102.932 | 0.4875132 | air | asphere |
| 12 | 25.32451 | 2.051925 | 2.0017 / 20.7054 | element 6, asphere |
| 13 | 25.23753 | 0.473796 | air | asphere |
| 14 | 9.059042 | 6.5858 | 1.883 / 40.8069 | element 7, asphere |
| 15 | 12.60061 | 2.57945 | air | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -6.146571 |
| 4 | 599.5886 |
| 5 | 234.969 |
| 6 | -4.917852 |
| 7 | 599.5992 |
| 8 | -251.0632 |
| 9 | -115.0723 |
| 10 | -1.590163 |
| 11 | 34.19842 |
| 12 | -22.22202 |
| 13 | -3.16313 |
| 14 | -1.299423 |
| 15 | -2.95842 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.42 | mm | 0.02 | printed | text, description of Embodiment 4 |
| bf | paraxial focus from the last surface of the table |  | 2.57945 | mm | 1 | printed | text, description of Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The first line of the table
  gives the distance and the diameter of the pupil of the eye.
- In one line of the table the cells of thickness, diameter and conic constant are pushed to the
  right in the text. Read as an air space, the focal length follows.
- Only the middle of the field is sharp with this table: about 10 degrees off the axis the rays no
  longer meet at the display. The formula of the patent has terms of even powers next to K, but
  the tables print K only, so terms seem to be missing. The focal length is not touched by this.
- The table was read by an AI from the text of the patent and traced before it was taken.
