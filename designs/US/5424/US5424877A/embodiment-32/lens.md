# Endoscope objective, 7 elements, 1 mm, f/6.84

- lens: US5424877A/embodiment-32
- source: US5424877A
- example: Embodiment 32, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 6.84
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Observation optical system for
endoscopes". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/6.84.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 18.2648 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.9132.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2283 | 1.7682 / 71.79 | element 1 |
| 2 | 3.0167 | 0.2192 | air |  |
| 3 | infinity | 0.1826 | 1.788 / 47.43 | element 2 |
| 4 | 0.6201 | 0.274 | air |  |
| 5 | infinity | 3.0587 | 1.788 / 47.43 |  |
| 6 | infinity | 1.3915 | 1.788 / 47.38 | element 3, stop |
| 7 | -1.8673 | 0.1651 | air |  |
| 8 | 2.4066 | 1.3699 | 1.62041 / 60.27 | element 4 |
| 9 | -1.2264 | 0.4566 | 1.78472 / 25.71 | element 5 |
| 10 | 1.8035 | 1.065 | air |  |
| 11 | 4.6779 | 2.0695 | 1.6727 / 32.1 | element 6 |
| 12 | infinity | 1.0406 | 1.713 / 53.84 | element 7 |
| 13 | -3.7547 | 1.80996 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 32 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the image distance for the printed object distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
