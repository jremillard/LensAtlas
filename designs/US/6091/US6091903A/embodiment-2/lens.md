# Lens with several focus positions, 9 elements, 123.03 to 106.78 mm, f/4 to 6.1

- lens: US6091903A/embodiment-2
- source: US6091903A
- example: Embodiment 2, in text.md
- type: lens with several focus positions
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 123.03 to 106.78
- f_number: 4 to 6.1
- half_field_deg: not given
- magnification: 0 to -1
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by Asahi Kogaku Kabushiki Kaisha from the patent "Macro lens
system". It has 9 elements with spherical surfaces only. The focal length is 123.03 to 106.78 mm at
f/4 to 6.1. It is used at a magnification of 0 to -1. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 123.03 | 4 | not given | infinity | 0 | 2.5 | 73.04107 |
| 2 | 106.78 | 6.1 | not given | 174.0368 | -1 | 46.25 | 102.1506 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.772 | 6 | 1.7859 / 44.2 | element 1 |
| 2 | 157.715 | 3.15 | air |  |
| 3 | 31.485 | 7.43 | 1.618 / 63.4 | element 2 |
| 4 | 78.328 | 2.1 | 1.54072 / 47.2 | element 3 |
| 5 | 19.348 | 18.08 | air |  |
| 6 | -568.389 | 3.56 | 1.48749 / 70.2 | element 4 |
| 7 | -40.259 | 2.44 | air |  |
| 8 | -23.313 | 3.18 | 1.64769 / 33.8 | element 5 |
| 9 | -212.213 | 8.18 | 1.734 / 51.5 | element 6 |
| 10 | -27.323 | 1.5 | air |  |
| 11 | infinity | d11 | air | stop in the patent, stop |
| 12 | 175.681 | 2.1 | 1.7725 / 49.6 | 11 in the patent, element 7 |
| 13 | 53.55 | 14.5 | air | 12 in the patent |
| 14 | -288.38 | 3 | 1.58913 / 61.2 | 13 in the patent, element 8 |
| 15 | 288.38 | 5.18 | air | 14 in the patent |
| 16 | 102.818 | 4.87 | 1.7859 / 44.2 | 15 in the patent, element 9 |
| 17 | -356.902 | d17 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 123.03 | mm | 0.492 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 73.04 | mm | 0.292 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 106.78 | mm | 0.427 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 102.16 | mm | 0.409 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification 0 and -1 but no object distance. The object distance and the
  last thickness are calculated from it.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated -4.61171). The
  patent prints spaces for this position that do not give them.
