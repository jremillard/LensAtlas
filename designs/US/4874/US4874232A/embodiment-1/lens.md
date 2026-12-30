# Zoom lens, 6 elements, 10 to 15.45 mm, f/3.45

- lens: US4874232A/embodiment-1
- source: US4874232A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 10 to 15.45
- f_number: 3.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Imaging optical system". It has 6 elements
with spherical surfaces only. The focal length is 10 to 15.45 mm at f/3.45. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of -273.448 from surface 1. It is a virtual one: the light runs towards it.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.2032.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | d7 | d9 | d13 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 3.452 | not given | 0.602 | 0.547 | 1.827 | 2.28447 |
| 2 | 12.32 | 3.452 | not given | 0.465 | 1.307 | 1.203 | 2.28469 |
| 3 | 15.45 | 3.452 | not given | 0.602 | 1.936 | 0.438 | 2.28245 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1641 | air | stop |
| 2 | infinity | 0.5469 | 1.51633 / 64.15 |  |
| 3 | infinity | 1.9141 | air |  |
| 4 | infinity | 0.5469 | 1.51633 / 64.15 |  |
| 5 | infinity | 1.7501 | air |  |
| 6 | infinity | 4.9221 | 1.79952 / 42.24 |  |
| 7 | infinity | d7 | air |  |
| 8 | 4.939 | 1.679 | 1.51633 / 64.15 | element 1 |
| 9 | 13.8556 | d9 | air |  |
| 10 | infinity | 4.0798 | 1.54869 / 45.55 |  |
| 11 | infinity | 0.6563 | air |  |
| 12 | -4.7137 | 0.4375 | 1.883 / 40.78 | element 2 |
| 13 | 9.2885 | d13 | air |  |
| 14 | infinity | 1.6407 | 1.6968 / 55.52 | element 3 |
| 15 | -5.5242 | 0.1094 | air |  |
| 16 | 16.6803 | 1.3672 | 1.51633 / 64.15 | element 4 |
| 17 | -146.5059 | 0.1094 | air |  |
| 18 | 5.3787 | 2.1876 | 1.6968 / 55.52 | element 5 |
| 19 | infinity | 0.5305 | 1.84666 / 23.78 | element 6 |
| 20 | 9.5165 | 1.2032 | air |  |
| 21 | infinity | 3.5548 | 1.54869 / 45.55 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 12.32 | mm | 0.0493 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 15.45 | mm | 0.0618 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens stands behind the eyepiece of an endoscope. The table prints the object point 273.448.
  Taken as a point behind the stop, towards which the light runs, the image stays at the same place
  in all three positions to 0.002 mm; with an object in front or at infinity it would move by 0.5 mm
  or more.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
