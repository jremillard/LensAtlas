# Endoscope objective, 7 elements, 3.849 mm, f/5

- lens: US4976524A/embodiment-3
- source: US4976524A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.849
- f_number: 5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes
to be used for observing the interior of pipes". It has 7 elements and 2 aspheric surfaces. The
focal length is 3.849 mm at f/5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.6352 | 0.7 | 1.883 / 40.78 | element 1, asphere |
| 2 | 1.8674 | 3.9106 | air | asphere |
| 3 | -16.0896 | 2 | 1.697 / 48.51 | element 2 |
| 4 | 4.0931 | 2 | 1.6727 / 32.1 | element 3 |
| 5 | -5.3191 | 0.5 | air |  |
| 6 | infinity | 1 | 1.51633 / 64.15 | stop |
| 7 | infinity | 1.3 | air |  |
| 8 | -45.2022 | 1.4 | 1.53256 / 45.91 | element 4 |
| 9 | -2.7134 | 0.5 | 1.84666 / 23.78 | element 5 |
| 10 | -4.115 | 0.1 | air |  |
| 11 | 5.6043 | 1.6 | 1.72916 / 54.68 | element 6 |
| 12 | -7.054 | 0.5 | 1.72825 / 28.46 | element 7 |
| 13 | 4.4921 | 1.8 | air |  |
| 14 | infinity | 3.5 | 1.54869 / 45.55 |  |
| 15 | infinity | 7.718 | 1.695 / 42.16 |  |
| 16 | infinity | 0.002 | air |  |
| 17 | infinity | 1.082 | 1.695 / 42.16 |  |
| 18 | infinity | -1.211088 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -2.6474 | -2.6149E-04 | 8.879E-04 | -1.2935E-05 |
| 2 | 0.3418 | 5.1464E-04 | 2.3016E-05 | -2.7431E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.849 | mm | 0.0154 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says that the term a_i is the one of the order i+1, so its a_3, a_5 and a_7 are A4, A6
  and A8 here.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent also has a conical mirror, its surface 1, 4.1 mm in front of the lens. It is an asphere
  with the radius -0.0001 mm, K = -3.9828 and A4 = -3.4712E-04, A6 = 1.085E-05, A8 = -1.3672E-07, A10
  = 6.2392E-10. It is left out here, because the light comes from the side and the printed focal
  length is the one of the lens without it. So surface 1 here is surface 2 of the patent.
