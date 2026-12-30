# Zoom lens, 9 elements, 121.03 to 105.93 mm, f/3.8 to 6.1

- lens: US6154324A/embodiment-2
- source: US6154324A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 121.03 to 105.93
- f_number: 3.8 to 6.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 9
elements with spherical surfaces only. The focal length is 121.03 to 105.93 mm at f/3.8 to 6.1. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 121.03 | 3.8 | not given | 1.5 | 2.5 | 76.005997 |
| 2 | 105.93 | 6.1 | not given | 24.65 | 24.66 | -9.109651 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.062 | 5.42 | 1.7859 / 44.2 | element 1 |
| 2 | 172.275 | 5.23 | air |  |
| 3 | 31.424 | 5.51 | 1.618 / 63.4 | element 2 |
| 4 | 53.142 | 2.1 | 1.53287 / 47.4 | element 3 |
| 5 | 20.068 | 15.77 | air |  |
| 6 | 7732.467 | 3.67 | 1.48749 / 70.2 | element 4 |
| 7 | -44.02 | 3.25 | air |  |
| 8 | -24.226 | 4 | 1.65165 / 33.1 | element 5 |
| 9 | -561.977 | 8.3 | 1.736 / 51.2 | element 6 |
| 10 | -28.393 | d10 | air |  |
| 11 | infinity | d11 | air | stop in the patent, stop |
| 12 | 362.574 | 2.1 | 1.78184 / 44.4 | 11 in the patent, element 7 |
| 13 | 62.188 | 2.37 | air | 12 in the patent |
| 14 | 624.291 | 2.3 | 1.52 / 63.8 | 13 in the patent, element 8 |
| 15 | 94.883 | 16.43 | air | 14 in the patent |
| 16 | 104.157 | 5 | 1.7859 / 44.2 | 15 in the patent, element 9 |
| 17 | -304.447 | d17 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 121.03 | mm | 0.484 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 76 | mm | 0.304 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 105.93 | mm | 0.424 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 96.84 | mm | 0.387 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated -9.10965). The
  patent means something else, or the number was misread.
