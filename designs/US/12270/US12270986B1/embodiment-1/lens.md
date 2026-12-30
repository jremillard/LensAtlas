# Headset eyepiece, 7 elements, 18.43 mm

- lens: US12270986B1/embodiment-1
- source: US12270986B1
- example: Embodiment 1, in text.md
- type: headset eyepiece
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.43
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Shenzhen NED Optics Co., Ltd from the patent "Eyepiece optical system and
head-mounted display device". It has 7 elements and 13 conic surfaces. The focal length is 18.43 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: 4.6 mm diameter at the stop.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15.8 | air | pupil of the eye, stop |
| 2 | infinity | 3.407723 | 1.7433 / 49.3358 | element 1 |
| 3 | -14.87849 | 0.12 | air | asphere |
| 4 | 22076.84 | 6.088057 | 1.7433 / 49.3358 | element 2, asphere |
| 5 | -260.0417 | 2.800673 | air | asphere |
| 6 | -7.735551 | 2.726589 | 1.6422 / 22.4088 | element 3, asphere |
| 7 | 768.164 | 0.13 | air | asphere |
| 8 | -114.8729 | 2.1 | 1.63973 / 23.5305 | element 4, asphere |
| 9 | 107.0679 | 0.12 | air | asphere |
| 10 | 17.04604 | 9 | 1.81 / 41.0001 | element 5, asphere |
| 11 | -106.709 | 0.12 | air | asphere |
| 12 | 53.23379 | 2 | 1.6422 / 22.4088 | element 6, asphere |
| 13 | 46.53978 | 0.12 | air | asphere |
| 14 | 8.003615 | 4.562981 | 1.81 / 41.0001 | element 7, asphere |
| 15 | 10.86173 | 5.874754 | air | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -6.146571 |
| 4 | -1238.406 |
| 5 | 250.3185 |
| 6 | -3.498216 |
| 7 | 2222.581 |
| 8 | -816.3275 |
| 9 | -303.324 |
| 10 | -1.952561 |
| 11 | 35.5017 |
| 12 | -100.3201 |
| 13 | -3.264508 |
| 14 | -1.740125 |
| 15 | -2.969822 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.43 | mm | 0.02 | printed | text, description of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 5.874754 | mm | 1 | printed | text, description of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The first line of the table
  gives the distance and the diameter of the pupil of the eye.
- Only the middle of the field is sharp with this table: about 10 degrees off the axis the rays no
  longer meet at the display. The formula of the patent has terms of even powers next to K, but
  the tables print K only, so terms seem to be missing. The focal length is not touched by this.
- The table was read by an AI from the text of the patent and traced before it was taken.
