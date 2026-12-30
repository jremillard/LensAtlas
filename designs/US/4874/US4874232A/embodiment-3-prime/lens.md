# Zoom lens, 6 elements, 6.441 to 9.956 mm, f/3

- lens: US4874232A/embodiment-3-prime
- source: US4874232A
- example: Embodiment 3', in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 6.441 to 9.956
- f_number: 3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Imaging optical system". It has 6 elements
with spherical surfaces only. The focal length is 6.441 to 9.956 mm at f/3. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of -202.59 from surface 1. It is a virtual one: the light runs towards it.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.77.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | d1 | d3 | d5 | d7 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.441 | 3 | not given | 5.843 | 0.405 | 0.485 | 1.353 | 1.051 |
| 2 | 7.946 | 3 | not given | 5.741 | 0.507 | 0.949 | 0.889 | 1.05077 |
| 3 | 9.956 | 3 | not given | 5.843 | 0.405 | 1.514 | 0.324 | 1.05103 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | 3.6592 | 1.2439 | 1.51633 / 64.15 | element 1 |
| 3 | 10.2654 | d3 | air |  |
| 4 | infinity | 3.0216 | 1.54869 / 45.55 |  |
| 5 | infinity | d5 | air |  |
| 6 | -3.4923 | 0.3241 | 1.883 / 40.78 | element 2 |
| 7 | 6.8817 | d7 | air |  |
| 8 | infinity | 1.2156 | 1.6968 / 55.52 | element 3 |
| 9 | -4.0989 | 0.081 | air |  |
| 10 | 9.0555 | 1.2966 | 1.51633 / 64.15 | element 4 |
| 11 | -16.2565 | 0.081 | air |  |
| 12 | 3.4822 | 1.8233 | 1.6968 / 55.52 | element 5 |
| 13 | infinity | 0.5673 | 1.78472 / 25.71 | element 6 |
| 14 | 3.4631 | 0.7253 | air |  |
| 15 | infinity | 1.6207 | 1.54869 / 45.55 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.441 | mm | 0.0258 | printed | lens table of Embodiment 3 lens table 4 in text.md |
| f_2 | focal length | position 2 | 7.946 | mm | 0.0318 | printed | lens table of Embodiment 3 lens table 4 in text.md |
| f_3 | focal length | position 3 | 9.956 | mm | 0.0398 | printed | lens table of Embodiment 3 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens stands behind the eyepiece of an endoscope. The table prints the object point 202.59.
  Taken as a point behind the stop, towards which the light runs, the image stays at the same place
  in all three positions to 0.0003 mm; with an object in front or at infinity it would move by 0.5
  mm or more.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
