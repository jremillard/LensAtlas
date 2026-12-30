# Reflex viewfinder with relay lens and focusing aid on the second picture

- lens: US6314242B1/embodiment-2
- source: US6314242B1
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 14
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The through-the-lens viewfinder of a single-lens camera, by Olympus. The camera lens (surfaces 1
to 15) forms the first picture behind a beam splitter, which sends part of the light to the camera
chip. A relay of plastic and glass lenses makes the picture upright, and one eyepiece lens shows
it to the eye. The mirrors are left out, so the light runs straight. A small patch in the middle
of surface 33 shows whether the picture is sharp.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 36, the pupil of the eye.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at the eye for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.235 | 4.7 | 1.6968 / 55.53 | element 1 |
| 2 | infinity | 1 | air |  |
| 3 | 96.193 | 1.8 | 1.60311 / 60.64 | element 2 |
| 4 | 16.304 | 4.4 | air |  |
| 5 | -164.796 | 1.4 | 1.51633 / 64.14 | element 3 |
| 6 | 14.132 | 6.02 | air |  |
| 7 | 19.023 | 2.2 | 1.84666 / 23.78 | element 4 |
| 8 | 27.718 | 21.8759 | air |  |
| 9 | infinity | 14.825 | air | stop of the camera lens |
| 10 | 27.656 | 4.48 | 1.72916 / 54.68 | element 5 |
| 11 | -20.537 | 0.1 | air |  |
| 12 | -18.827 | 0.9 | 1.84666 / 23.78 | element 6 |
| 13 | -168.916 | 4.5129 | air |  |
| 14 | 55.74 | 4 | 1.56014 / 60 | element 7 |
| 15 | -20.391 | 1.9405 | air |  |
| 16 | infinity | 4.04 | 1.51633 / 64.14 | prism of the beam splitter, the half mirror is its rear face |
| 17 | infinity | 4.67 | 1.51633 / 64.14 | prism of the beam splitter |
| 18 | infinity | 6.5 | air |  |
| 19 | infinity | 6.6 | air | mirror face, light turned (drawn straight) |
| 20 | infinity | 1.7 | air | first picture |
| 21 | 14.386 | 4 | 1.49241 / 57.66 | element 8 |
| 22 | -41.772 | 5.7 | air |  |
| 23 | infinity | 6.9 | air | mirror, drawn straight |
| 24 | 6.058 | 5.1 | 1.6968 / 55.53 | element 9 |
| 25 | -31.253 | 0.91 | air |  |
| 26 | -4.451 | 1.67 | 1.5927 / 35.3 | element 10 |
| 27 | 7.853 | 0.47 | air |  |
| 28 | 17.731 | 5 | 1.6968 / 55.53 | element 11 |
| 29 | -7.902 | 6.72 | air |  |
| 30 | infinity | 6.98 | air | mirror, drawn straight |
| 31 | 15.345 | 8.3 | 1.5254 / 56.25 | glass block with curved front, cut in two by surface 32, element 12 |
| 32 | infinity | 6.65 | 1.5254 / 56.25 | element 13 |
| 33 | -30.082 | 25.3 | air | at the second picture, focusing aid in its middle |
| 34 | 27.718 | 3.5 | 1.49241 / 57.66 | element 14 |
| 35 | -24.798 | 15 | air |  |
| 36 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -5.557900E-05 | 2.210700E-07 | -4.242500E-09 | 2.796200E-11 |
| 22 | 0 | -1.500000E-04 | 1.200000E-06 | 0 | 0 |
| 35 | 0 | 5.672600E-05 | -2.680900E-06 | 3.432800E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| first_image | paraxial focus of surfaces 1 to 20 behind surface 20 | object at infinity | 0 | mm | 0.1 | printed | text, surface 20 is the first picture |
| f_eyepiece | focal length of the eyepiece | surfaces 34 and 35 | 27.2 | mm | 0.4 | printed | condition (2) in the text, 0.410 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.05 dioptres (1/m; negative: as from an object in front
  of the eye) for an object at infinity.
- The angular magnification of 0.419 is calculated from the table. The patent prints none.
- The field is not printed. The second picture has a frame of 12.6 mm diagonal. The F-number at
  the first picture is 2.8.
- The patent prints A6 of surface 35 as -2.6809 x 10^-4. The first embodiment has the same surface
  with 10^-6, and only with 10^-6 do the rays leave parallel. The corrected number is used.
- The patent prints no focal length for this embodiment. Its condition (2), with the printed
  index, angle, pixel size and F-number, gives 27.2 mm for the part behind the focusing aid; 27.18
  mm was traced for the eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
