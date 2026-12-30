# Zoom lens, 12 elements, 76 to 146 mm, f/3.6

- lens: US4582399A/embodiment-1
- source: US4582399A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 76 to 146
- f_number: 3.6
- magnification: 0 and -1/50
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 76 to 146 mm at f/3.6. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d5 | d10 | d13 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 76 | infinity | 3.6 | 2.202 | 24.862 | 8.787 | 48.18337 |
| 2 | 77.815 | 3755 | not given | 5.621 | 24.862 | 8.787 | 48.18335 |
| 3 | 146 | infinity | 3.6 | 30.288 | 0.603 | 4.959 | 48.18411 |
| 4 | 144.63 | 7502.5 | not given | 31.974 | 0.603 | 4.959 | 48.18412 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.4266 | 6.5 | 1.62041 / 60.27 | element 1 |
| 2 | -114.0061 | 2.5 | 1.80518 / 25.43 | element 2 |
| 3 | -503.991 | 0.2 | air |  |
| 4 | 143.0552 | 4 | 1.48749 / 70.15 | element 3 |
| 5 | -1820.1154 | d5 | air |  |
| 6 | -131.4978 | 4 | 1.80518 / 25.43 | element 4 |
| 7 | -45.0313 | 1.7 | 1.48749 / 70.15 | element 5 |
| 8 | 55.4949 | 4 | air |  |
| 9 | -44.459 | 1.4 | 1.56873 / 63.16 | element 6 |
| 10 | 145.6729 | d10 | air |  |
| 11 | 156.1381 | 6.5 | 1.5725 / 57.76 | element 7 |
| 12 | -26.4575 | 2 | 1.71736 / 29.51 | element 8 |
| 13 | -61.9129 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 25.2207 | 5.9 | 1.48749 / 70.15 | element 9 |
| 16 | 4203.7771 | 1.5512 | air |  |
| 17 | -626.0682 | 2.1369 | 1.834 / 37.16 | element 10 |
| 18 | 135.8456 | 21.1918 | air |  |
| 19 | 77.2753 | 3.2 | 1.65016 / 39.39 | element 11 |
| 20 | -149.1128 | 5 | air |  |
| 21 | -20.9916 | 1.9866 | 1.7725 / 49.66 | element 12 |
| 22 | -45.9368 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76 | mm | 0.304 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 146 | mm | 0.584 | printed | Embodiment 1 in text.md |
| m_2 | magnification | position 2 | -0.02 |  | 0.05 | printed | Embodiment 1 and the text on focusing in text.md |
| m_4 | magnification | position 4 | -0.02 |  | 0.05 | printed | Embodiment 1 and the text on focusing in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a second value of d5 at each end for focusing to the magnification 1/50, with
  the first group moved to the front. The object distance of these positions is not printed; it is
  calculated so that the image stays in its place, and gives the magnification 1/50 within 4
  percent.
- Radius r_6 is printed as 131.4978. It is taken as -131.4978: all the other embodiments have a
  negative radius of this size there.
- Index n_4 is printed as 1.89518 in the description and as 1.80518 in the claim. The claim is
  right, with the Abbe number 25.43 it is a known glass.
- Space d_18 is printed as 21.918, with one digit less than all the other numbers. It is taken as
  21.1918: only then is the focal length of the rear group 92.384 (printed 92.383) and that of the
  whole lens 76.00 and 146.00 (printed 76.0 and 146.0).
- The table was read by an AI from the text of the patent and traced before it was taken.
