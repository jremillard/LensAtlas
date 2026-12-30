# Headset eyepiece, 7 elements, 23.53 mm

- lens: US12270986B1/embodiment-2
- source: US12270986B1
- example: Embodiment 2, in text.md
- type: headset eyepiece
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.53
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Shenzhen NED Optics Co., Ltd from the patent "Eyepiece optical system and
head-mounted display device". It has 7 elements and 13 conic surfaces. The focal length is 23.53 mm.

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
| 1 | infinity | 12.8 | air | pupil of the eye, stop |
| 2 | infinity | 3.885466 | 1.69385 / 53.151 | element 1 |
| 3 | -16.45194 | 0.6670202 | air | asphere |
| 4 | -747.332 | 6.341151 | 1.6779 / 54.8966 | element 2, asphere |
| 5 | -225.4723 | 2.89298 | air | asphere |
| 6 | -13.52536 | 2.439331 | 1.6422 / 22.4088 | element 3, asphere |
| 7 | 548.7992 | 1.523476 | air | asphere |
| 8 | -399.6486 | 2.150289 | 1.63973 / 23.5305 | element 4, asphere |
| 9 | 130.5086 | 0.8724883 | air | asphere |
| 10 | 26.39314 | 6.178573 | 1.69384 / 53.151 | element 5, asphere |
| 11 | -96.75791 | 0.5660111 | air | asphere |
| 12 | 54.70553 | 3.591928 | 1.7555 / 45.5949 | element 6, asphere |
| 13 | -889.8934 | 0.4919027 | air | asphere |
| 14 | 8.805296 | 4.562981 | 1.6779 / 54.8966 | element 7, asphere |
| 15 | 6.59979 | 5.690173 | air | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -6.142025 |
| 4 | -600 |
| 5 | 219.7358 |
| 6 | -7.413937 |
| 7 | 475.887 |
| 8 | -242.9395 |
| 9 | 50.14229 |
| 10 | -1.210546 |
| 11 | 48.83982 |
| 12 | -86.68603 |
| 13 | 600 |
| 14 | -2.765948 |
| 15 | -4.414588 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.53 | mm | 0.02 | printed | text, description of Embodiment 2 |
| bf | paraxial focus from the last surface of the table |  | 5.690173 | mm | 1 | printed | text, description of Embodiment 2 |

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
