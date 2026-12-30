# Endoscope objective, 14 elements, 1 mm, f/9.1

- lens: US4986642A/embodiment-19
- source: US4986642A
- example: Embodiment 19, in text.md
- type: endoscope objective
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 9.1
- half_field_deg: 71.05
- wavelength_um: 0.5876
- reading: AI

## Description

An objective by Olympus for the tip of an endoscope with a video sensor. It looks almost to the
side: the field is 142.1 degrees wide, for looking at the inside of a tube, the wall included. An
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
- Half field: 71.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2337 | 1.8061 / 40.95 | element 1 |
| 2 | 1.5991 | 1.1432 | air | asphere |
| 3 | 1.5569 | 0.3735 | 1.883 / 40.78 | element 2 |
| 4 | 1.7491 | 0.3325 | air |  |
| 5 | 4.4949 | 0.5109 | 1.72 / 41.98 | element 3 |
| 6 | -5.882 | 0.1516 | air |  |
| 7 | -3.0884 | 0.3524 | 1.883 / 40.78 | element 4 |
| 8 | 2.3779 | 0.7328 | 1.64769 / 33.8 | element 5 |
| 9 | -2.0791 | 0.126 | air |  |
| 10 | -5.7663 | 0.3389 | 1.883 / 40.78 | element 6 |
| 11 | 1.2176 | 0.3996 | 1.61293 / 37 | element 7 |
| 12 | -25.4187 | 0.2875 | air |  |
| 13 | infinity | 0.1551 | air | stop |
| 14 | -1.2876 | 0.0982 | 1.7725 / 49.66 | element 8 |
| 15 | -1.5787 | 0.6155 | 1.6727 / 32.1 | element 9 |
| 16 | -1.9929 | 0.3249 | air |  |
| 17 | -1.9919 | 0.5966 | 1.56384 / 60.69 | element 10 |
| 18 | -3.1955 | 0.0932 | air |  |
| 19 | infinity | 0.2331 | 1.51633 / 64.15 | plane-parallel plate |
| 20 | infinity | 0.5639 | air |  |
| 21 | 7.1534 | 0.6527 | 1.53256 / 45.91 | element 11 |
| 22 | -1.7845 | 0.2331 | 1.84666 / 23.78 | element 12 |
| 23 | -2.809 | 0.0466 | air |  |
| 24 | 3.3785 | 0.7366 | 1.72916 / 54.68 | element 13 |
| 25 | -3.5129 | 0.2331 | 1.72825 / 28.46 | element 14 |
| 26 | 14.5134 | 1.2613 | air | asphere |
| 27 | infinity | 1.1981 | 1.54869 / 45.55 | prism or filter plate |
| 28 | infinity | 0.6993 | 1.51633 / 64.25 | prism or filter plate |
| 29 | infinity | 3.5981 | 1.695 / 42.16 | prism or filter plate |
| 30 | infinity | 0.0009 | air |  |
| 31 | infinity | 0.5044 | 1.695 / 42.16 | prism or filter plate |
| 32 | infinity | 0.0007 | air |  |
| 33 | infinity | 0.2331 | 1.51633 / 64.15 | prism or filter plate |
| 34 | infinity | -0.1994205 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 2.8196E-02 | -1.0679E-03 | -9.419E-03 |
| 26 | 0 | -9.5353E-03 | 1.3881E-02 | -3.165E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 19 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints P = 1 + K for the aspheric surfaces.
- The last printed surface is the back of the last plate. The picture of a distant object lies 0.20
  in front of it (paraxial).
- The table was read by an AI from the text of the patent and traced before it was taken.
