# Endoscope objective, 10 elements, 2.2467 to 2.8306 mm, f/9.2645 to 11.7298

- lens: US6295155B1/embodiment-2
- source: US6295155B1
- example: Embodiment 2 in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, xy polynomial
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 2.2467 to 2.8306
- f_number: 9.2645 to 11.7298
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus with a movable lens and one cubic phase plate at the stop, from
the patent on frequency converting devices. The plate blurs the picture by the same amount over a
long range of distances, and a computer makes it sharp again. The table gives two positions of the
movable lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- XY terms: the sag is z = sum of C x^i y^j, with x and y in mm from the axis.

## System

- Object at a distance of 15.6138 from surface 1.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.8.
- Image plane: the back of the last glass plate.

| position | focal length | object distance | F-number | d13 | d16 | d26 |
|---|---|---|---|---|---|---|
| 1 | 2.2467 | 15.6138 | 9.2645 | 1.1638 | 3.4946 | -6.77413e-05 |
| 2 | 2.8306 | 8.2729 | 11.7298 | 2.0414 | 2.617 | -6.26968e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.52 | 1.883 / 40.76 | element 1 |
| 2 | 1.667 | 0.8758 | air |  |
| 3 | infinity | 0.62 | 1.514 / 75 | plate |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.4 | 1.51633 / 64.14 | plate |
| 6 | infinity | 0.9026 | air |  |
| 7 | -6.4 | 0.9 | 1.84666 / 23.78 | element 2 |
| 8 | 6.4 | 0.77 | 1.51742 / 52.43 | element 3 |
| 9 | -2.665 | 0.1515 | air |  |
| 10 | 4.451 | 0.9 | 1.51633 / 64.14 | element 4 |
| 11 | -4.451 | 0.0438 | air |  |
| 12 | infinity | 0.2 | 1.51633 / 64.14 | stop, phase plate |
| 13 | infinity | d13 | air |  |
| 14 | -4.921 | 0.3 | 1.6968 / 55.53 | element 5 |
| 15 | 2.28 | 0.72 | 1.80518 / 25.42 | element 6 |
| 16 | 4.518 | d16 | air |  |
| 17 | infinity | 1.37 | 1.72916 / 54.68 | element 7 |
| 18 | -5.353 | 2.3792 | air |  |
| 19 | 5.353 | 1.37 | 1.72916 / 54.68 | element 8 |
| 20 | infinity | 0.3343 | air |  |
| 21 | -14.844 | 0.5 | 1.84666 / 23.78 | element 9 |
| 22 | 3.57 | 2.1 | 1.6228 / 57.05 | element 10 |
| 23 | -22.349 | 2.3441 | air |  |
| 24 | infinity | 2.6 | 1.51633 / 64.14 | plate |
| 25 | infinity | 1.25 | 1.51633 / 64.14 | plate |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| term | surface 12 |
|---|---|
| K | 0 |
| x^3 y^0 | 0.1 |
| x^0 y^3 | 0.1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.2467 | mm | 0.00899 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 2.8306 | mm | 0.0113 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- State (b) follows from the text: the movable lens (surfaces 14 to 16) goes 0.8776 mm towards the
  image. The printed focal length of 2.8306 mm then comes out, and both objects are sharp at the
  back of the last plate.
- The stop is a square of 0.78 mm along x and y, on the phase plate.
- A third state of the patent, with the stop and the plate moved by 1.8 mm, is not listed.
- The table was read by an AI from the text of the patent and traced before it was taken.
