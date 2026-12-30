# Zoom lens, 13 elements, 36.09 to 80.81 mm, f/4.2

- lens: US4842385A/example-2
- source: US4842385A
- example: Example 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.09 to 80.81
- f_number: 4.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 36.09 to 80.81 mm at f/4.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d10 | d21 | d26 |
|---|---|---|---|---|---|
| 1 | 36.09 | 4.2 | 56.69 | 2.18 | 49.29583 |
| 2 | 62.06 | 4.2 | 20.1 | 16.92 | 48.8012 |
| 3 | 80.81 | 4.2 | 4.5 | 32.9 | 47.92754 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.77 | 2.77 | 1.60311 / 60.7 | element 1 |
| 2 | 844.52 | 0.15 | air |  |
| 3 | 67.4 | 1.28 | 1.804 / 46.6 | element 2 |
| 4 | 25.75 | 9.92 | air |  |
| 5 | 665.52 | 5.14 | 1.63636 / 35.4 | element 3 |
| 6 | -68.11 | 0.3 | air |  |
| 7 | -67.87 | 2.5 | 1.804 / 46.6 | element 4 |
| 8 | 81.124 | 1.57 | air |  |
| 9 | 41.49 | 4.29 | 1.80518 / 25.4 | element 5 |
| 10 | 82.68 | d10 | air |  |
| 11 | 56.4 | 4.76 | 1.713 / 53.8 | element 6 |
| 12 | -312.94 | 0.09 | air |  |
| 13 | 31.67 | 3.74 | 1.7725 / 49.6 | element 7 |
| 14 | 63.88 | 2.6 | air |  |
| 15 | infinity | 0.3 | air | stop |
| 16 | 31.42 | 3.08 | 1.713 / 53.8 | element 8 |
| 17 | 65.06 | 1.24 | air |  |
| 18 | 721.92 | 2.65 | 1.84666 / 23.9 | element 9 |
| 19 | 21.51 | 4.31 | air |  |
| 20 | 152.39 | 4.26 | 1.762 / 40.1 | element 10 |
| 21 | -56.91 | d21 | air |  |
| 22 | -116.73 | 1.4 | 1.79952 / 42.2 | element 11 |
| 23 | 37.37 | 1.8 | 1.56732 / 42.8 | element 12 |
| 24 | 59.63 | 2.78 | air |  |
| 25 | 79.94 | 3.66 | 1.6668 / 33 | element 13 |
| 26 | -83.61 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.09 | mm | 0.144 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 62.06 | mm | 0.248 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 80.81 | mm | 0.323 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 90.075). The
  focal lengths of all three lens groups come out as printed, and the image stays in place within
  0.4 mm for the printed object distance of 4 m. So the printed 80.81 mm is probably a misprint.
- The patent prints a back focus of 48.48 mm for an object at 4 m. The table gives 49.6 to 50.0 mm.
- Surface 15 is printed with a radius of 0.0. It is a plane without glass, taken as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
