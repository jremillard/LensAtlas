# Projection lens, 4 elements, 160 mm, f/1.2

- lens: US4889417A/embodiment-5
- source: US4889417A
- example: Embodiment 5 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 160
- f_number: 1.2
- magnification: 0.143
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Konishiroku Photo Industry Co., Ltd. from the patent "Projection lens for
television projector". It has 4 elements and 3 aspheric surfaces. The focal length is 160 mm at
f/1.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1330.279 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 850 | 7 | 1.49305 / 55 | element 1, asphere |
| 2 | infinity | 134 | air |  |
| 3 | 164.343 | 26 | 1.51841 / 64.1 | element 2 |
| 4 | -498.52 | 0.5 | air |  |
| 5 | -5430.159 | 11 | 1.49305 / 55 | element 3, asphere |
| 6 | -249.618 | 147 | air |  |
| 7 | -69.74 | 4 | 1.49305 / 58.3 | element 4, asphere |
| 8 | infinity | 6.44 | air |  |
| 9 | infinity | 10 | 1.54 | plate |
| 10 | infinity | -0.002439182 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 17.9019 | -5.7677E-08 | -2.5196E-12 | -1.38072E-16 | 2.38682E-20 |
| 5 | -3.85136 | -6.36521E-08 | -1.14203E-12 | 1.17986E-17 | 0 |
| 7 | -2.78436 | -5.09941E-07 | 2.21985E-11 | 2.3901E-16 | 7.60977E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 160 | mm | 0.64 | printed | Embodiment 5 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.143 |  | 0.005 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading of the first list of aspheric terms names the "second surface". Used here: surface 1.
  Surface 2 is flat in this embodiment, and with the terms there the light on the axis is spread
  over 17 mm; on surface 1 over 0.2 mm.
- The object distance is calculated from the printed magnification -0.143. The picture tube then
  lies at the inner face of its glass plate, the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
