# Endoscope objective, 6 elements, 1 mm, f/6.71

- lens: US5005957A/embodiment-15
- source: US5005957A
- example: Embodiment 15, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.71
- half_field_deg: 37.69
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 6 elements and one aspheric surface. The focal length is 1 mm at f/6.71, with a
half field of 37.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.685 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2195 | 1.769 / 64.15 |  |
| 2 | infinity | 0.1098 | air |  |
| 3 | 2.2137 | 0.2744 | 1.8061 / 40.95 | element 1, asphere |
| 4 | 0.4281 | 0.2195 | air |  |
| 5 | infinity | 0.7695 | 1.8061 / 40.95 |  |
| 6 | infinity | 2.0845 | 1.8061 / 40.95 | element 2, stop |
| 7 | -1.2562 | 0.1647 | air |  |
| 8 | 1.9566 | 1.0154 | 1.60311 / 60.7 | element 3 |
| 9 | -0.9929 | 0.2195 | 1.84666 / 23.78 | element 4 |
| 10 | -4.8679 | 0.2744 | air |  |
| 11 | -0.8676 | 0.3293 | 1.84666 / 23.78 | element 5 |
| 12 | -33.1108 | 0.1482 | air |  |
| 13 | 1.8412 | 0.5982 | 1.6516 / 58.52 | element 6 |
| 14 | -2.9468 | 1.240004 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 2.3287E-01 | -8.3235E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 15 in text.md |
| f_element2 | focal length of element 2 in air |  | 1.535 | mm | 0.0123 | printed | lens table of Embodiment 15 in text.md |
| ih | image height of the chief ray, magnitude | 37.685 deg | 0.6751 | mm | 0.0135 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  1.55837). The patent means something else, or the number was misread.
