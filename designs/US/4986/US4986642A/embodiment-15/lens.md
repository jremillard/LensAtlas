# Endoscope objective, 16 elements, 1 mm, f/4.7

- lens: US4986642A/embodiment-15
- source: US4986642A
- example: Embodiment 15, in text.md
- type: endoscope objective
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.7
- half_field_deg: 73.25
- wavelength_um: 0.5876
- reading: AI

## Description

An objective by Olympus for the tip of an endoscope with a video sensor. It looks almost to the
side: the field is 146.5 degrees wide, for looking at the inside of a tube, the wall included. An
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
- Half field: 73.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5151 | 1.8061 / 40.95 | element 1, asphere |
| 2 | 1.548 | 1.0947 | air |  |
| 3 | -32.0618 | 0.2382 | 1.883 / 40.78 | element 2 |
| 4 | 1.9176 | 0.4829 | air |  |
| 5 | -40.3883 | 0.5473 | 1.72 / 41.98 | element 3 |
| 6 | -3.8023 | 0.264 | air |  |
| 7 | -8.3419 | 0.322 | 1.883 / 40.78 | element 4 |
| 8 | 3.2531 | 0.9723 | 1.64769 / 33.8 | element 5 |
| 9 | -2.7882 | 0.4572 | air |  |
| 10 | -11.0959 | 0.5023 | 1.883 / 40.78 | element 6 |
| 11 | 1.6864 | 0.7727 | 1.61293 / 37 | element 7 |
| 12 | -3.6716 | 0.1159 | air |  |
| 13 | -29.0264 | 0.8564 | 1.51742 / 52.41 | element 8 |
| 14 | -1.226 | 0.3091 | 1.883 / 40.78 | element 9 |
| 15 | -1.6085 | 0.2576 | air |  |
| 16 | infinity | 0.3735 | air | stop |
| 17 | -1.6954 | 0.2704 | 1.7725 / 49.66 | element 10 |
| 18 | 1.4205 | 0.9659 | 1.6727 / 32.1 | element 11 |
| 19 | -9.1777 | 0.5924 | air |  |
| 20 | -4.3535 | 0.9015 | 1.56384 / 60.69 | element 12 |
| 21 | -2.0509 | 0.1288 | air |  |
| 22 | infinity | 0.322 | 1.51633 / 64.15 | plane-parallel plate |
| 23 | infinity | 0.7727 | air |  |
| 24 | 9.8802 | 0.9015 | 1.53256 / 45.91 | element 13 |
| 25 | -2.3117 | 0.322 | 1.84666 / 23.78 | element 14 |
| 26 | -3.8751 | 0.0644 | air |  |
| 27 | 4.5422 | 1.0174 | 1.72916 / 54.68 | element 15 |
| 28 | -4.5422 | 0.322 | 1.72825 / 28.46 | element 16 |
| 29 | 3.1314 | 0.953 | air |  |
| 30 | infinity | 1.6549 | 1.54869 / 45.55 | prism or filter plate |
| 31 | infinity | 0.9659 | 1.51633 / 64.15 | prism or filter plate |
| 32 | infinity | 4.9697 | 1.695 / 42.16 | prism or filter plate |
| 33 | infinity | 0.0013 | air |  |
| 34 | infinity | 0.6967 | 1.695 / 42.16 | prism or filter plate |
| 35 | infinity | 0.001 | air |  |
| 36 | infinity | 0.322 | 1.51633 / 64.15 | prism or filter plate |
| 37 | infinity | -0.2161932 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 |
|---|---|---|---|---|
| 1 | 0 | 4.734E-02 | 2.8486E-03 | 1.383E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 15 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 13 is printed as 1.51472; 1.51742 is used, the glass that belongs to the Abbe
  number 52.41, as in embodiments 16 and 17.
- The patent prints P = 1 + K for the aspheric surfaces.
- Surface 1 is plane with a term in r², which acts like a radius: A2 = 0.05 is a radius of 10.
- The last printed surface is the back of the last plate. The picture of a distant object lies 0.22
  in front of it (paraxial).
- The table was read by an AI from the text of the patent and traced before it was taken.
