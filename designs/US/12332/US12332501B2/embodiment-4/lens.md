# Headset eyepiece, 6 elements, 15.87 mm

- lens: US12332501B2/embodiment-4
- source: US12332501B2
- example: Embodiment 4, in text.md
- type: headset eyepiece
- elements: 6
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.87
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Shenzhen NED Optics Co., Ltd from the patent "Eyepiece optical system and
head-mounted display device". It has 6 elements and twelve conic surfaces. The focal length is 15.87
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: 5 mm diameter at the stop.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 13.1 | air | pupil of the eye, stop |
| 2 | 30.68126 | 5.935817 | 1.788 / 47.5166 | element 1, asphere |
| 3 | -28.98167 | 2.113071 | air | asphere |
| 4 | -6.790489 | 1.999997 | 1.63278 / 23.3082 | element 2, asphere |
| 5 | -23.50787 | 0.1000008 | air | asphere |
| 6 | -49.89426 | 4.129826 | 1.883 / 40.8069 | element 3, asphere |
| 7 | -13.11922 | 0.09998696 | air | asphere |
| 8 | 16.51443 | 6.476413 | 1.80279 / 46.7741 | element 4, asphere |
| 9 | 112.2519 | 0.514182 | air | asphere |
| 10 | 53.70569 | 2.000009 | 1.66059 / 20.4012 | element 5, asphere |
| 11 | 10.55577 | 0.6134579 | air | asphere |
| 12 | 14.01979 | 2.415996 | 1.53498 / 55.7955 | element 6, asphere |
| 13 | 11.92243 | 4.218798 | air | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -9.534987 |
| 3 | 0.6623671 |
| 4 | -1.578825 |
| 5 | -38.33472 |
| 6 | 0.22223 |
| 7 | -1.444129 |
| 8 | 0.3683406 |
| 9 | -1559.711 |
| 10 | -2.2797 |
| 11 | -2.387286 |
| 12 | -1.179926 |
| 13 | 0.08420257 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.87 | mm | 0.02 | printed | text, description of Embodiment 4 |
| bf | paraxial focus from the last surface of the table |  | 4.218798 | mm | 1 | printed | text, description of Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The first line of the table
  gives the distance and the diameter of the pupil of the eye.
- In one line of the table the cells of thickness, diameter and conic constant are pushed to the
  right in the text. Read as an air space, the focal length follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
