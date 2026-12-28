# Zoom lens, 8 elements, 74 to 111 mm

- lens: US7126761B2/embodiment-1
- source: US7126761B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 74 to 111
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom optical system". It has 8 elements with
spherical surfaces only. The focal length is 74 to 111 mm. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -240, not a plane.

| position | focal length | F-number | half field (deg) | object distance | d4 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 74 | not given | not given | 49.43 | 6.1793 | 6.0118 | 16.5857 | 15.4912 |
| 2 | 83.25 | not given | not given | 46.397 | 3.4688 | 17.8272 | 13.8438 | 12.1612 |
| 3 | 92.5 | not given | not given | 45.1714 | 1.5004 | 26.411 | 9.246 | 11.3692 |
| 4 | 101.75 | not given | not given | 45 | 0.1906 | 33.2021 | 4.5385 | 10.7669 |
| 5 | 111 | not given | not given | 45 | 0.1 | 38.498 | 0.1 | 10 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.61710222 | 5.15352709 | 1.751118 / 32.0203 | element 1 |
| 2 | -55.3882785 | 7.45299917 | air |  |
| 3 | -29.4021317 | 3 | 1.744823 / 28.0118 | element 2 |
| 4 | 153.3705502 | d4 | air |  |
| 5 | 38.00839083 | 6.03659406 | 1.491871 / 69.9199 | element 3 |
| 6 | -165.678943 | 2.20140471 | air |  |
| 7 | 60.23046648 | 3 | 1.638997 / 34.5361 | element 4 |
| 8 | 29.8716607 | d8 | air |  |
| 9 | -60.6051538 | 3 | 1.755201 / 27.5795 | element 5 |
| 10 | 168.0378757 | 9.16794612 | air |  |
| 11 | 4400.600764 | 7.80822089 | 1.62041 / 60.3236 | element 6 |
| 12 | -42.2103158 | 0.1 | air |  |
| 13 | 114.0586817 | 6.38130649 | 1.724122 / 46.4918 | element 7 |
| 14 | -115.481562 | d14 | air |  |
| 15 | -109 | 3 | 1.755201 / 27.5795 | element 8 |
| 16 | -259.447529 | d16 | air |  |
| 17 | infinity | 240 | air | stop in the patent, stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 74 | mm | 0.296 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 83.25 | mm | 0.333 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 92.5 | mm | 0.37 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 101.75 | mm | 0.407 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 111 | mm | 0.444 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions, number of
  surfaces, object distance, curved image surface.
- Projection zoom: object (panel, height 8.89) 45 to 49.43 before surface 1, stop of diameter 40
  behind surface 16, image of radius -240 a further 240 on. d8 at f=92.5 is printed as 25.411;
  26.411 is used, because with it the total length matches the other positions and f comes out
  right.
