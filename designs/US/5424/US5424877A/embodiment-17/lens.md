# Endoscope objective, 6 elements, 1 mm, f/7.12

- lens: US5424877A/embodiment-17
- source: US5424877A
- example: Embodiment 17, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 7.12
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Observation optical system for
endoscopes". It has 6 elements and 2 aspheric surfaces. The focal length is 1 mm at f/7.12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 12.3153 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.2315.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3079 | 1.7682 / 71.79 | element 1 |
| 2 | 1.289 | 0.4803 | air |  |
| 3 | 2.882 | 0.2463 | 1.78472 / 25.71 | element 2, asphere |
| 4 | 0.8189 | 0.3853 | air |  |
| 5 | infinity | 1.868 | 1.7725 / 49.66 |  |
| 6 | infinity | 4.1624 | 1.7725 / 49.66 | element 3, stop |
| 7 | -3.2267 | 1.6246 | air |  |
| 8 | 4.9893 | 1.8261 | 1.51633 / 64.15 | element 4 |
| 9 | -3.9785 | 1.1977 | 1.84666 / 23.78 | element 5 |
| 10 | 22.2049 | 1.5955 | 1.56384 / 60.69 | element 6 |
| 11 | -4.3091 | 5.18319 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.7648E-01 | -2.6174E-02 | 0 |
| 11 | -2.2863 | 3.7904E-03 | -1.5203E-03 | -3.1287E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the image distance for the printed object distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
