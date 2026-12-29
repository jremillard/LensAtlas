# Endoscope objective, 4 elements, 1 mm

- lens: US4867546A/embodiment-6
- source: US4867546A
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 33.24
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endoscope". It has 4 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half field
of 33.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 33.241 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.1406 | 0.8005 | 1.883 / 40.76 | element 1 |
| 2 | 1.1345 | 4.1302 | air | asphere |
| 3 | infinity | 0.368 | air | stop |
| 4 | 6.9159 | 0.8469 | 1.6968 / 55.52 | element 2 |
| 5 | -4.1736 | 1.7075 | air |  |
| 6 | 2.8187 | 1.9723 | 1.64 / 60.09 | element 3, asphere |
| 7 | -1.4348 | 0.5801 | 1.84666 / 23.88 | element 4 |
| 8 | -4.0238 | 1.231979 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -9.2345E-02 | 3.3387E-02 |
| 6 | 0 | -7.9246E-03 | 3.6822E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_element1 | focal length of element 1 in air |  | -2.002 | mm | 0.016 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `f_element1` (calculated
  -2.02224). The patent means something else, or the number was misread.
