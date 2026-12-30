# Endoscope objective, 13 elements, 1 mm, f/7.9

- lens: US4986642A/embodiment-21
- source: US4986642A
- example: Embodiment 21, in text.md
- type: endoscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 7.9
- half_field_deg: 73.2
- wavelength_um: 0.5876
- reading: AI

## Description

An objective by Olympus for the tip of an endoscope with a video sensor. It looks almost to the
side: the field is 146.4 degrees wide, for looking at the inside of a tube, the wall included. An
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
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 73.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.1744 | 0.3522 | 1.78472 / 25.71 | element 1, asphere |
| 2 | 2.1612 | 0.7383 | air |  |
| 3 | -27.5173 | 0.2483 | 1.67003 / 47.25 | element 2 |
| 4 | 1.7754 | 0.4832 | air |  |
| 5 | -12.2444 | 0.2248 | 1.6935 / 53.23 | element 3 |
| 6 | 4.1759 | 0.9089 | air |  |
| 7 | 45.2934 | 0.2081 | 1.883 / 40.78 | element 4 |
| 8 | 3.1181 | 0.9904 | 1.64769 / 33.8 | element 5 |
| 9 | -2.1117 | 2.4683 | air |  |
| 10 | -3.8865 | 0.89 | 1.883 / 40.78 | element 6 |
| 11 | 0.9464 | 0.3222 | 1.64769 / 33.8 | element 7 |
| 12 | -2.1675 | 0.2685 | air |  |
| 13 | infinity | 0.3895 | air | stop |
| 14 | -1.178 | 0.2752 | 1.7859 / 44.18 | element 8 |
| 15 | -0.6712 | 1.2807 | 1.56384 / 60.69 | element 9 |
| 16 | -1.917 | 0.1342 | air | asphere |
| 17 | infinity | 0.6712 | 1.51633 / 64.15 | plane-parallel plate |
| 18 | infinity | 0.8725 | air |  |
| 19 | 10.2985 | 0.9396 | 1.53256 / 45.91 | element 10 |
| 20 | -2.4095 | 0.3356 | 1.84666 / 23.78 | element 11 |
| 21 | -4.0391 | 0.0671 | air |  |
| 22 | 4.7344 | 1.0739 | 1.72916 / 54.68 | element 12 |
| 23 | -4.7344 | 0.3356 | 1.72825 / 28.46 | element 13 |
| 24 | 3.2639 | 1.2081 | air |  |
| 25 | infinity | 2.3491 | 1.54869 / 45.55 | prism or filter plate |
| 26 | infinity | 5.1801 | 1.695 / 42.16 | prism or filter plate |
| 27 | infinity | 0.0013 | air |  |
| 28 | infinity | 0.7262 | 1.695 / 42.16 | prism or filter plate |
| 29 | infinity | 0.0011 | air |  |
| 30 | infinity | 0.3356 | 1.5166 / 64.15 | prism or filter plate |
| 31 | infinity | -0.1584779 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.2757 | 1.8319E-03 | -2.9742E-05 | 5.8713E-07 | 4.1324E-08 | -8.6217E-09 | 5.2716E-09 | 3.1216E-12 | -1.6519E-10 | -1.153E-13 |
| 16 | -0.7357 | -1.1837E-03 | 1.6746E-02 | -1.2472E-02 | -1.0773E-02 | -1.1794E-02 | 3.8049E-10 | 3.2762E-17 | -9.0619E-19 | -3.7055E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 21 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the number 18 for surfaces 18 and 19.
- The patent prints P = 1 + K for the aspheric surfaces.
- The last printed surface is the back of the last plate. The picture of a distant object lies 0.16
  in front of it (paraxial).
- The table was read by an AI from the text of the patent and traced before it was taken.
