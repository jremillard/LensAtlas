# Wide-angle lens, 9 elements, 100 mm, f/2.8

- lens: US5321554A/embodiment-6
- source: US5321554A
- example: Embodiment 6, in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Inverse telescopic wide angle lens". It has
9 elements and one aspheric surface. The focal length is 100 mm at f/2.8, with a half field of 50
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.5185 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 979.796 | 5.413 | 1.77279 / 49.45 | element 1 |
| 2 | 94.079 | 99.066 | air | asphere |
| 3 | 276.586 | 29.774 | 1.77279 / 49.45 | element 2 |
| 4 | 126.733 | 104.566 | 1.62004 / 36.27 | element 3 |
| 5 | -525.89 | 18.135 | air |  |
| 6 | 169.788 | 43.307 | 1.57501 / 41.42 | element 4 |
| 7 | -71.525 | 10.826 | 1.7481 / 52.3 | element 5 |
| 8 | -3830.195 | 16.24 | air |  |
| 9 | -16113.44 | 37.352 | 1.77279 / 49.45 | element 6 |
| 10 | -104.122 | 10.826 | 1.80518 / 25.35 | element 7 |
| 11 | 234.356 | 7.037 | air |  |
| 12 | -303.505 | 14.616 | 1.62041 / 60.14 | element 8 |
| 13 | -98.727 | 1.082 | air |  |
| 14 | 751.268 | 18.947 | 1.62041 / 60.14 | element 9 |
| 15 | -212.51 | 206.762 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was missing here and was added from the text of the patent: the patent names
  surface 2 a parabola (its kappa = 0 is 1 + K).
