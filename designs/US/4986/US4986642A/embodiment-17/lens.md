# Endoscope objective, 16 elements, 1 mm, f/4.7

- lens: US4986642A/embodiment-17
- source: US4986642A
- example: Embodiment 17, in text.md
- type: endoscope objective
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.7
- half_field_deg: 72.9
- wavelength_um: 0.5876
- reading: AI

## Description

An objective by Olympus for the tip of an endoscope with a video sensor. It looks almost to the
side: the field is 145.8 degrees wide, for looking at the inside of a tube, the wall included. An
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
- Half field: 72.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4937 | 1.8061 / 40.95 | element 1, asphere |
| 2 | 1.5629 | 1.1256 | air |  |
| 3 | -8.5863 | 0.1802 | 1.883 / 40.78 | element 2 |
| 4 | 4.5944 | 0.4995 | air |  |
| 5 | 11.7043 | 0.5609 | 1.72 / 41.98 | element 3 |
| 6 | -6.6151 | 0.275 | air |  |
| 7 | -4.1044 | 0.3246 | 1.883 / 40.78 | element 4 |
| 8 | 3.4956 | 1.0251 | 1.64769 / 33.8 | element 5 |
| 9 | -3.0565 | 0.4506 | air |  |
| 10 | -5.0551 | 0.4573 | 1.883 / 40.78 | element 6 |
| 11 | 1.7793 | 0.7863 | 1.61293 / 37 | element 7 |
| 12 | -7.3603 | 0.0724 | air |  |
| 13 | 4.0732 | 0.8412 | 1.51742 / 52.41 | element 8 |
| 14 | -1.2464 | 0.2909 | 1.883 / 40.78 | element 9 |
| 15 | -1.7144 | 0.3487 | air |  |
| 16 | infinity | 0.2796 | air | stop |
| 17 | -1.6877 | 0.2167 | 1.7725 / 49.66 | element 10 |
| 18 | -2.8333 | 0.983 | 1.6727 / 32.1 | element 11 |
| 19 | -8.267 | 0.5844 | air |  |
| 20 | -3.0761 | 0.9385 | 1.56384 / 60.69 | element 12 |
| 21 | -2.2304 | 0.1372 | air |  |
| 22 | infinity | 0.3429 | 1.51633 / 64.15 | plane-parallel plate |
| 23 | infinity | 0.823 | air |  |
| 24 | 10.524 | 0.9602 | 1.53256 / 45.91 | element 13 |
| 25 | -2.4623 | 0.3429 | 1.84666 / 23.78 | element 14 |
| 26 | -4.1276 | 0.0686 | air |  |
| 27 | 4.8381 | 1.0837 | 1.72916 / 54.68 | element 15 |
| 28 | -4.8381 | 0.3429 | 1.72825 / 28.46 | element 16 |
| 29 | 4.2672 | 1.0151 | air | asphere |
| 30 | infinity | 1.7627 | 1.54869 / 45.55 | prism or filter plate |
| 31 | infinity | 1.0288 | 1.51633 / 64.15 | prism or filter plate |
| 32 | infinity | 5.2936 | 1.695 / 42.16 | prism or filter plate |
| 33 | infinity | 0.0014 | air |  |
| 34 | infinity | 0.7421 | 1.695 / 42.16 | prism or filter plate |
| 35 | infinity | 0.0011 | air |  |
| 36 | infinity | 0.3429 | 1.51633 / 64.15 | prism or filter plate |
| 37 | infinity | -0.1517516 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 1 | 0 | 4.9679E-02 | 5.2268E-03 | -6.3762E-05 | 0 |
| 29 | 0 | 0 | 5.6168E-04 | 7.6142E-04 | -1.6854E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 17 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- The thickness d18 is missing in the table. The 0.983 used here is calculated: only this value
  gives the printed focal length of 1. The picture then also lies at the same place in the last
  plate as in the sister embodiments.
- Index 1.7285 of surface 28 is taken as 1.72825 and the missing index of the last plate as 1.51633,
  as in all sister embodiments.
- The patent prints P = 1 + K for the aspheric surfaces.
- Surface 1 is plane with a term in r², which acts like a radius: A2 = 0.05 is a radius of 10.
- The last printed surface is the back of the last plate. The picture of a distant object lies 0.15
  in front of it (paraxial).
- The table was read by an AI from the text of the patent and traced before it was taken.
