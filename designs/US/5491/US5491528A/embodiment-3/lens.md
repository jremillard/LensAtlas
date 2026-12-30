# Real-image viewfinder with a prism objective, magnification 0.45

- lens: US5491528A/embodiment-3
- source: US5491528A
- example: Embodiment 3, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 28.1
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus for a lens-shutter camera, from the patent "Real image mode finder optical
system having an objective lens integrated as a prism with a reflective surface". The objective is
a single long piece of plastic with aspheric ends that also turns the light round the corner. A
prism with a curved face turns the picture upright, and a lens shows it to the eye. So the whole
finder has only three parts.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7, the pupil of the eye.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at the eye for
  drawings.
- Half field: 28.1 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.4622 | 12.446 | 1.4924 / 57.7 | objective with two reflecting faces, unfolded, element 1 |
| 2 | -9.8755 | 2.601 | air |  |
| 3 | 21.5326 | 28.5 | 1.4924 / 57.7 | prism, unfolded, element 2 |
| 4 | infinity | 1.5 | air |  |
| 5 | 17.4342 | 2.495 | 1.4924 / 57.7 | element 3 |
| 6 | -26.5239 | 15 | air |  |
| 7 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.7757 | -0.0011644 | 5.342200E-05 | -1.196300E-06 | 9.929400E-09 |
| 2 | 0.9306 | 0.0011786 | 9.039500E-05 | -1.035200E-05 | 3.206000E-07 |
| 5 | -0.0015 | -5.752700E-05 | 1.924000E-07 | -1.004200E-08 | 9.495600E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.45 |  | 0.01 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with about -0.7 dioptres. The patent does not print a value.
- The coefficient A4 of surface 5 is printed -0.57527 x 10^-3. With it the light at the edge of
  the eye pupil converges very differently from the middle (-4 instead of -1 dioptres). With 10^-4
  it is sharp. The same lens in embodiment 1 has -0.17402 x 10^-3 and another conic constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
