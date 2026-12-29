# Lithography lens, two times smaller, 100 mm

- lens: US5103342A/embodiment-2
- source: US5103342A
- example: Embodiment 2, Table 3A, in text.md
- type: lithography, lenses
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 11.1
- magnification: -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A lens by Dainippon Screen that copies the pattern of a mask onto a wafer, at half the size. One
plane plate in the middle is swapped: with a cemented pair of glasses the lens is sharp in the light
that is used to line up the mask, with a single plate in the light of the exposure. The table has
the cemented pair (first structure).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 261.779 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.04882 | 6.629734 | 1.6935 / 53.3 | element 1 |
| 2 | 346.75669 | 0.1 | air |  |
| 3 | 35.06825 | 5.776424 | 1.7003 / 47.8 | element 2 |
| 4 | 74.14126 | 3.245853 | air |  |
| 5 | 149.61818 | 3.244472 | 1.68893 / 31.2 | element 3 |
| 6 | 23.37074 | 3.822617 | air |  |
| 7 | infinity | 2 | 1.60729 / 49.2 | element 4 |
| 8 | 34.40785 | 3 | 1.61025 / 56.5 | element 5 |
| 9 | infinity | 18.486614 | air |  |
| 10 | -23.7342 | 3.291906 | 1.6935 / 53.3 | element 6 |
| 11 | -22.17396 | 1.938192 | air |  |
| 12 | -22.29975 | 7.911825 | 1.68893 / 31.2 | element 7 |
| 13 | -33.86792 | 0.1 | air |  |
| 14 | 991.26953 | 4.62492 | 1.61272 / 58.6 | element 8 |
| 15 | -61.12865 | 99.7688 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 3A in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification 0.5, like the distance of the image.
  The patent prints it without a sign; the image is real, so it is upside down.
- The second structure (Table 3B) has a plane plate of one glass instead of the cemented pair and is
  the same for the d line otherwise.
