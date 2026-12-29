# Endoscope objective, 7 elements, 1 mm, f/6.45

- lens: US5005957A/embodiment-18
- source: US5005957A
- example: Embodiment 18, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.45
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 7 elements and one aspheric surface. The focal length is 1 mm at f/6.45, with a
half field of 34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.12 | 1.769 / 64.15 |  |
| 2 | infinity | 0.06 | air |  |
| 3 | 2.4002 | 0.39 | 1.78472 / 25.71 | element 1, asphere |
| 4 | infinity | 0.12 | 1.58144 / 40.75 | element 2 |
| 5 | 0.2856 | 0.24 | air |  |
| 6 | infinity | 0.7583 | 1.8061 / 40.95 |  |
| 7 | infinity | 2.05 | 1.8061 / 40.95 | element 3, stop |
| 8 | -1.2964 | 0.09 | air |  |
| 9 | 2.4878 | 0.9001 | 1.60311 / 60.7 | element 4 |
| 10 | -0.9469 | 0.3 | 1.84666 / 23.88 | element 5 |
| 11 | -4.1536 | 0.8491 | air |  |
| 12 | -0.8161 | 0.3 | 1.58144 / 40.75 | element 6 |
| 13 | infinity | 0.6901 | 1.60311 / 60.7 | element 7 |
| 14 | -1.195 | 0.982203 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 3 | 0 | 4.578E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 18 in text.md |
| ih | image height of the chief ray, magnitude | 34.0 deg | 0.65 | mm | 0.013 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.884335). The
  patent means something else, or the number was misread.
