# Zoom projection lens, 1.4 times

- lens: US6989940B2/embodiment-4
- source: US6989940B2
- example: Table 10, in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens for projectors with light valves. The table runs from the screen to the panel. The
flat glass at the end stands for the color prism. By Fujinon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: 0.0845 behind surface 16, the middle of the space.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | d12 | d16 | d20 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | inf | 0.388 | 0.009 | 0.169 | 0.312 | 2.04 | 15 |
| 2 | inf | 0.213 | 0.031 | 0.375 | 0.257 | 2.24 | 12.5 |
| 3 | inf | 0.077 | 0.064 | 0.58 | 0.156 | 2.42 | 10.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.777 | 0.115 | 1.83400 / 37.2 |  |
| 2 | -184.771 | 0.259 | air |  |
| 3 | 21.826 | 0.041 | 1.49700 / 81.5 |  |
| 4 | 0.777 | 0.105 | air |  |
| 5 | -1.6 | 0.038 | 1.75520 / 27.5 |  |
| 6 | 1.14 | 0.109 | air |  |
| 7 | 1.644 | 0.058 | 1.84666 / 23.8 |  |
| 8 | 10.341 | d8 | air |  |
| 9 | 2.337 | 0.069 | 1.72916 / 54.7 |  |
| 10 | -2.63 | 0.171 | air |  |
| 11 | 0.9 | 0.067 | 1.77250 / 49.6 |  |
| 12 | 4.016 | d12 | air |  |
| 13 | 0.851 | 0.112 | 1.69680 / 55.5 |  |
| 14 | -2.875 | 0.015 | air |  |
| 15 | -2.289 | 0.032 | 1.69895 / 30.1 |  |
| 16 | 0.52 | d16 | air |  |
| 17 | -1.347 | 0.029 | 1.48749 / 70.2 |  |
| 18 | 0.756 | 0.015 | air |  |
| 19 | 0.792 | 0.062 | 1.80100 / 39.5 |  |
| 20 | 2.527 | d20 | air |  |
| 21 | -1.391 | 0.035 | 1.76182 / 26.5 |  |
| 22 | 1.85 | 0.028 | air |  |
| 23 | 74.75 | 0.078 | 1.77250 / 49.6 |  |
| 24 | -1.128 | 0.004 | air |  |
| 25 | 1.378 | 0.089 | 1.80400 / 46.6 |  |
| 26 | -4.814 | 0.223 | air |  |
| 27 | 1.199 | 0.098 | 1.62041 / 60.3 |  |
| 28 | infinity | 0.117 | air |  |
| 29 | infinity | 0.549 | 1.51633 / 64.1 |  |
| 30 | infinity | 0.024 | air |  |
| 31 | infinity | 0.05305121 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 10 or the table of the spaces |
| f_2 | focal length | position 2 | 1.2 | mm | 0.0048 | printed | Table 10 or the table of the spaces |
| f_3 | focal length | position 3 | 1.4 | mm | 0.0056 | printed | Table 10 or the table of the spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- Stop: the text says that the effective stop, where the middle ray of the outer field crosses the
  axis, lies between the third and the fourth group, without a distance. The middle of the space
  is taken. It is the middle at position 1; the space changes with the zoom.
- The table was read by an AI from the text of the patent and traced before it was taken.
