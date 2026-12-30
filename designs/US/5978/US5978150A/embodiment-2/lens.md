# Camera lens, 16 elements, 14.9 to 84.6 mm, f/2.1 to 3.3

- lens: US5978150A/embodiment-2
- source: US5978150A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 14.9 to 84.6
- f_number: 2.1 to 3.3
- half_field_deg: 20.26 to 3.91
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 14.9 to 84.6 mm at f/2.1 to 3.3, with a half field of 20.26 to
3.91 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 691.628 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 | d23 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.9 | 2.1 | 20.26 | 0.543 | 48.147 | 1.839 | 12.305 | 37.421 |
| 2 | not given | not given | not given | 3.956 | 42.642 | 4.495 | 11.741 | 37.421 |
| 3 | not given | not given | not given | 10.03 | 31.759 | 10.602 | 10.442 | 37.421 |
| 4 | not given | not given | not given | 12.457 | 26.834 | 13.775 | 9.768 | 37.421 |
| 5 | not given | not given | not given | 16.772 | 16.733 | 21.123 | 8.206 | 37.421 |
| 6 | 84.6 | 3.3 | 3.91 | 18.669 | 11.607 | 24.828 | 7.729 | 37.421 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5168 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | 95.149 | 1.8 | 1.80518 / 25.3 | element 1 |
| 4 | 32.5 | 7.5 | 1.6935 / 53.7 | element 2 |
| 5 | 450.818 | 0.2 | air |  |
| 6 | 35.766 | 5 | 1.67025 / 57.5 | element 3 |
| 7 | 128.037 | d7 | air |  |
| 8 | 52.414 | 1.2 | 1.744 / 45 | element 4 |
| 9 | 18.713 | 5.8 | air |  |
| 10 | -78.828 | 1.1 | 1.74443 / 49.5 | element 5 |
| 11 | 33.009 | 5 | 1.80518 / 25.3 | element 6 |
| 12 | -61.573 | 1 | air |  |
| 13 | -70 | 1 | 1.77279 / 49.5 | element 7 |
| 14 | 48.774 | d14 | air |  |
| 15 | 85.366 | 2.4 | 1.49782 / 82.5 | element 8 |
| 16 | -51.796 | 0.2 | air |  |
| 17 | 26.828 | 2.2 | 1.49782 / 82.5 | element 9 |
| 18 | 135.689 | d18 | air |  |
| 19 | -125.126 | 2.4 | 1.80518 / 25.3 | element 10 |
| 20 | -22 | 1 | 1.6172 / 54 | element 11 |
| 21 | 42.781 | 3 | air |  |
| 22 | -17.301 | 1 | 1.6228 / 57 | element 12 |
| 23 | -263.797 | d23 | air |  |
| 24 | -66.992 | 3.5 | 1.77279 / 49.5 | element 13 |
| 25 | -20.832 | 0.2 | air |  |
| 26 | -123.185 | 5.5 | 1.49782 / 82.5 | element 14 |
| 27 | -15.5 | 1 | 1.80518 / 25.3 | element 15 |
| 28 | -40.78 | 0.2 | air |  |
| 29 | 28.524 | 4 | 1.49782 / 82.5 | element 16 |
| 30 | -141.037 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.9 | mm | 0.0596 | printed | lens table of Embodiment 2 in text.md |
| f_6 | focal length | position 6 | 84.6 | mm | 0.338 | printed | lens table of Embodiment 2 in text.md |
| magnification_1 | magnification | position 1 | -0.02 |  | 0.0006 | printed | lens table of Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.025 |  | 0.0006 | printed | lens table of Embodiment 2 in text.md |
| magnification_3 | magnification | position 3 | -0.04 |  | 0.0006 | printed | lens table of Embodiment 2 in text.md |
| magnification_4 | magnification | position 4 | -0.05 |  | 0.0006 | printed | lens table of Embodiment 2 in text.md |
| magnification_5 | magnification | position 5 | -0.08 |  | 0.0008 | printed | lens table of Embodiment 2 in text.md |
| magnification_6 | magnification | position 6 | -0.1 |  | 0.001 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 7, 14, 18, 23 of the patent change from position to position. The object
  stays where it is.
- The patent prints the focal length only for the two ends. The positions in between are named by
  their magnification.
