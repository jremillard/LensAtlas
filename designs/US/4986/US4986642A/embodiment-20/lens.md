# Endoscope objective, 16 elements, 1 mm, f/3.8

- lens: US4986642A/embodiment-20
- source: US4986642A
- example: Embodiment 20, in text.md
- type: endoscope objective
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.8
- half_field_deg: 72.95
- wavelength_um: 0.5876
- reading: AI

## Description

An objective by Olympus for the tip of an endoscope with a video sensor. It looks almost to the
side: the field is 145.9 degrees wide, for looking at the inside of a tube, the wall included. An
aspheric surface in front of the stop holds back the barrel distortion that such a lens has
otherwise. The part in front of the plane plate can be made as an adapter that is put on a normal
endoscope, and the light is turned by prisms behind the lenses, drawn here as straight blocks of
glass. All lengths are scaled to a focal length of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3981 | 1.883 / 40.78 | element 1, asphere |
| 2 | 1.8193 | 1.309 | air |  |
| 3 | -72.8908 | 0.2807 | 1.883 / 40.78 | element 2 |
| 4 | 2.7932 | 0.7149 | air |  |
| 5 | -5.6555 | 0.2276 | 1.72 / 50.25 | element 3 |
| 6 | -11.5634 | 1.1766 | air |  |
| 7 | -27.6215 | 0.2352 | 1.883 / 40.78 | element 4 |
| 8 | 3.2495 | 1.214 | 1.65128 / 38.25 | element 5 |
| 9 | -3.3711 | 1.7377 | air |  |
| 10 | -8.2722 | 0.6337 | 1.883 / 40.78 | element 6 |
| 11 | -1.8539 | 0.5996 | 1.67003 / 47.25 | element 7 |
| 12 | 7.652 | 1.6012 | air |  |
| 13 | 8.7536 | 1.0061 | 1.58144 / 40.75 | element 8 |
| 14 | -1.4719 | 0.3642 | 1.883 / 40.78 | element 9 |
| 15 | -5.6501 | 0.3036 | air |  |
| 16 | infinity | 0.4403 | air | stop |
| 17 | 16.7439 | 0.3111 | 1.883 / 40.78 | element 10 |
| 18 | 3.2671 | 0.9105 | 1.64769 / 33.8 | element 11 |
| 19 | 8.5524 | 0.6829 | air |  |
| 20 | -5.9879 | 0.6829 | 1.57309 / 42.57 | element 12 |
| 21 | -2.5176 | 0.1517 | air | asphere |
| 22 | infinity | 0.3794 | 1.51633 / 64.15 | plane-parallel plate |
| 23 | infinity | 0.9105 | air |  |
| 24 | 11.6419 | 1.0622 | 1.53256 / 45.91 | element 13 |
| 25 | -2.7238 | 0.3794 | 1.84666 / 23.78 | element 14 |
| 26 | -4.566 | 0.0759 | air |  |
| 27 | 5.352 | 1.1988 | 1.72916 / 54.68 | element 15 |
| 28 | -5.352 | 0.3794 | 1.72825 / 28.46 | element 16 |
| 29 | 3.6897 | 1.1229 | air |  |
| 30 | infinity | 1.9499 | 1.54869 / 45.55 | prism or filter plate |
| 31 | infinity | 1.1381 | 1.51633 / 64.15 | prism or filter plate |
| 32 | infinity | 5.8558 | 1.695 / 42.16 | prism or filter plate |
| 33 | infinity | 0.0015 | air |  |
| 34 | infinity | 0.8209 | 1.695 / 42.16 | prism or filter plate |
| 35 | infinity | 0.0012 | air |  |
| 36 | infinity | 0.3794 | 1.51633 / 64.15 | prism or filter plate |
| 37 | infinity | -0.136378 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 1 | 0 | 1.0402E-01 | 6.8546E-03 | -7.9544E-05 | 0 |
| 21 | 0 | 0 | -1.3817E-03 | 4.499E-04 | -3.6433E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 20 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints P = 1 + K for the aspheric surfaces.
- Surface 1 is plane with a term in r², which acts like a radius: A2 = 0.104 is a radius of 4.8.
- The last printed surface is the back of the last plate. The picture of a distant object lies 0.14
  in front of it (paraxial).
- The table was read by an AI from the text of the patent and traced before it was taken.
