# Endoscope objective, 11 elements, 1 mm, f/5

- lens: US4986642A/embodiment-18
- source: US4986642A
- example: Embodiment 18, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.202 | 1.8061 / 40.95 | element 1, asphere |
| 2 | 1.4616 | 1.2615 | air |  |
| 3 | -13.4981 | 0.3505 | 1.883 / 40.78 | element 2 |
| 4 | 2.9393 | 1.3078 | air |  |
| 5 | -40.1282 | 1.2811 | 1.60717 / 40.26 | element 3 |
| 6 | -3.0037 | 1.3906 | air |  |
| 7 | -34.4369 | 1.2036 | 1.497 / 81.61 | element 4 |
| 8 | -2.0586 | 0.2105 | air |  |
| 9 | infinity | 0.3601 | air | stop |
| 10 | -1.6992 | 0.2223 | 1.7725 / 49.66 | element 5 |
| 11 | 1.2067 | 1.0362 | 1.6727 / 32.1 | element 6 |
| 12 | -6.2799 | 0.6948 | air |  |
| 13 | -9.3087 | 0.9763 | 1.56384 / 60.69 | element 7 |
| 14 | -3.4161 | 0.1347 | air | asphere |
| 15 | infinity | 0.3367 | 1.51633 / 64.15 | plane-parallel plate |
| 16 | infinity | 0.8081 | air |  |
| 17 | -17.4362 | 0.9428 | 1.53256 / 45.91 | element 8 |
| 18 | -2.4312 | 0.3367 | 1.84666 / 23.78 | element 9 |
| 19 | -5.0008 | 0.0673 | air |  |
| 20 | 6.5728 | 1.064 | 1.72916 / 54.68 | element 10 |
| 21 | -4.3771 | 0.3367 | 1.72825 / 28.46 | element 11 |
| 22 | -15.403 | 0.9966 | air | asphere |
| 23 | infinity | 1.7306 | 1.54869 / 45.55 | prism or filter plate |
| 24 | infinity | 1.0101 | 1.51633 / 64.15 | prism or filter plate |
| 25 | infinity | 5.1973 | 1.695 / 42.16 | prism or filter plate |
| 26 | infinity | 0.0013 | air |  |
| 27 | infinity | 0.7286 | 1.695 / 42.16 | prism or filter plate |
| 28 | infinity | 0.0011 | air |  |
| 29 | infinity | 0.3367 | 1.51633 / 64.15 | prism or filter plate |
| 30 | infinity | -0.1815504 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 1 | 0 | 9.4982E-02 | 2.9303E-03 | 9.4836E-05 | 0 |
| 14 | 0 | 0 | -1.5782E-02 | 5.701E-04 | -6.2758E-04 |
| 22 | 0 | 0 | 4.1262E-03 | -3.2732E-06 | -9.4554E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0101 | printed | Embodiment 18 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 17 is printed as 1.53265; 1.53256 is used, as for the same glass in
  embodiments 14 to 21. The table gives a focal length of 1.0096 instead of 1, so another digit may
  be wrong; it could not be found.
- The patent prints P = 1 + K for the aspheric surfaces.
- Surface 1 is plane with a term in r², which acts like a radius: A2 = 0.095 is a radius of 5.3.
- The last printed surface is the back of the last plate. The picture of a distant object lies 0.18
  in front of it (paraxial).
- The table was read by an AI from the text of the patent and traced before it was taken.
