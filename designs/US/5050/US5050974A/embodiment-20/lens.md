# Endoscope objective, 5 elements, 1 mm, f/4.847

- lens: US5050974A/embodiment-20
- source: US5050974A
- example: Embodiment 20 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.847
- half_field_deg: 48.5
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 5 elements and 2 aspheric surfaces. The focal length is 1 mm at f/4.847, with a half field of
48.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2973 | 1.883 / 40.78 | element 1, asphere |
| 2 | 1.1731 | 0.3746 | air |  |
| 3 | infinity | 2.9845 | 1.8061 / 40.95 |  |
| 4 | infinity | 0.1189 | air | stop |
| 5 | 2.4507 | 0.434 | 1.72916 / 54.68 | element 2 |
| 6 | -4.4018 | 0.1189 | air |  |
| 7 | infinity | 0.8918 | 1.52 / 74 |  |
| 8 | infinity | 0.8323 | air |  |
| 9 | 3.1928 | 0.7729 | 1.51633 / 64.15 | element 3 |
| 10 | -1.0249 | 0.2973 | 1.84666 / 23.78 | element 4 |
| 11 | -1.9712 | 0.3158 | air |  |
| 12 | 4.2521 | 0.6421 | 1.72916 / 54.68 | element 5, asphere |
| 13 | infinity | 0.8918 | 1.54869 / 45.55 |  |
| 14 | infinity | 0.2378 | 1.51633 / 64.15 |  |
| 15 | infinity | -0.1308569 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 1 | 0 | 5.7318E-02 | 2.1885E-02 | -3.4067E-03 | 0 |
| 12 | -45.7174 | 0 | 2.6922E-02 | -4.3239E-02 | 2.3067E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 20 in text.md |
| ih | image height of the chief ray, magnitude | 48.5 deg | 0.981 | mm | 0.0196 | printed | Embodiment 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the prism (surface 3) is printed as 1.840610, with a digit too many. Used here:
  1.8061, the glass with the printed Abbe number 40.95, as in embodiment 21. With it the focal
  length is 1.000 (with 1.84061 it is 1.008) and the image height is as printed.
- The powers of ten of the aspheric terms of surface 1 are printed in a tangle: "E = 0.21885 x B =
  0.57318 x F = -0.34067 x 10^-2 10^-1, 10^-1". Read here as E and B x 10^-1 and F x 10^-2.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
