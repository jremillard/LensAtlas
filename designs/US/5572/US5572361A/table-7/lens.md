# Zoom binocular at its lowest power, 6x

- lens: US5572361A/table-7
- source: US5572361A
- example: Table 7, in text.md
- type: telescope
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- magnification: -6
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a zoom binocular, by Minolta. A front lens and two movable groups make an upside-down
picture, a long roof prism (drawn here as a straight glass block) turns it upright, and an eyepiece
of three lenses shows it to the eye. The invention is about the electronics: the binocular remembers
the eye distance and the eyesight of each user. From the patent "Binocular system with automatic
diopter power adjustment".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is taken to be at the d line (587.6 nm). The patent does not say it.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 24 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.977 | 6 | 1.51680 |  |
| 2 | -112.194 | 8 | air |  |
| 3 | -63.885 | 1.2 | 1.76500 |  |
| 4 | 2817.933 | 12.946 | air |  |
| 5 | -76.387 | 2 | 1.80100 |  |
| 6 | 36.393 | 25.594 | air |  |
| 7 | 63.97 | 4 | 1.75450 |  |
| 8 | -715.629 | 1 | air |  |
| 9 | 36.877 | 5 | 1.51680 |  |
| 10 | -53.466 | 10.027 | air |  |
| 11 | -27.288 | 1.2 | 1.83350 |  |
| 12 | -48.804 | 3.036 | air |  |
| 13 | infinity | 63.775 | 1.51680 |  |
| 14 | infinity | 8.033 | air |  |
| 15 | infinity | 4.932 | air | field frame, intermediate image |
| 16 | 1092.643 | 3.5 | 1.83350 |  |
| 17 | 11.254 | 7.5 | 1.62041 |  |
| 18 | -16.157 | 0.2 | air |  |
| 19 | 13.984 | 4.5 | 1.69680 |  |
| 20 | -153.772 | 12 | air |  |

Materials are the index only. Abbe numbers are not printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| field_image | distance of the intermediate image behind the prism | behind surface 14 | 8.033 | mm | 0.03 | printed | table, thickness r14 |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye | 0 | 1/m | 0.05 | printed | light enters and leaves parallel, last radius is the eye |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints only the lowest power of the zoom, not the magnification. The table gives 6.00
  times.
- The eye is 12 mm behind the last lens.
- The printed sum of all thicknesses, 184.443, agrees.
- Abbe numbers are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
