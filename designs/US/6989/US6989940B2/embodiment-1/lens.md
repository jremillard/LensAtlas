# Zoom projection lens, 1.5 times

- lens: US6989940B2/embodiment-1
- source: US6989940B2
- example: Table 1, in text.md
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
- Stop: 0.1385 behind surface 14, the middle of the space.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d7 | d11 | d14 | d17 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | inf | 0.395 | 0.005 | 0.277 | 0.234 | 2.04 | 15.1 |
| 2 | inf | 0.189 | 0.03 | 0.479 | 0.214 | 2.29 | 11.9 |
| 3 | inf | 0.04 | 0.043 | 0.735 | 0.093 | 2.58 | 9.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.253 | 0.18 | 1.83400 / 37.2 |  |
| 2 | -43.225 | 0.041 | 1.56384 / 60.7 |  |
| 3 | 0.764 | 0.403 | air |  |
| 4 | -1.335 | 0.038 | 1.62299 / 58.2 |  |
| 5 | 0.995 | 0.044 | air |  |
| 6 | 1.088 | 0.06 | 1.83400 / 37.2 |  |
| 7 | 2.468 | d7 | air |  |
| 8 | 3.415 | 0.064 | 1.80400 / 46.6 |  |
| 9 | -2.568 | 0.064 | air |  |
| 10 | 1.867 | 0.1 | 1.80400 / 46.6 |  |
| 11 | -5.769 | d11 | air |  |
| 12 | 1.021 | 0.207 | 1.80400 / 46.6 |  |
| 13 | -1.021 | 0.032 | 1.84666 / 23.8 |  |
| 14 | 0.791 | d14 | air |  |
| 15 | -1.002 | 0.029 | 1.48749 / 70.2 |  |
| 16 | 1.002 | 0.05 | 1.80610 / 40.9 |  |
| 17 | 2.345 | d17 | air |  |
| 18 | -1.135 | 0.035 | 1.51742 / 52.4 |  |
| 19 | 1.707 | 0.039 | air |  |
| 20 | -5.159 | 0.081 | 1.61800 / 63.3 |  |
| 21 | -0.882 | 0.005 | air |  |
| 22 | 1.411 | 0.094 | 1.77250 / 49.6 |  |
| 23 | -3.405 | 0.167 | air |  |
| 24 | 1.448 | 0.081 | 1.71300 / 53.9 |  |
| 25 | infinity | 0.117 | air |  |
| 26 | infinity | 0.549 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.08384691 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 or the table of the spaces |
| f_2 | focal length | position 2 | 1.25 | mm | 0.005 | printed | Table 1 or the table of the spaces |
| f_3 | focal length | position 3 | 1.5 | mm | 0.006 | printed | Table 1 or the table of the spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- Stop: the text says that the effective stop, where the middle ray of the outer field crosses the
  axis, lies between the third and the fourth group, without a distance. The middle of the space
  is taken. It is the middle at position 1; the space changes with the zoom.
- The table was read by an AI from the text of the patent and traced before it was taken.
