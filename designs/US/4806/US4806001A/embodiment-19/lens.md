# Endoscope objective, 7 elements, 1 mm, f/3

- lens: US4806001A/embodiment-19
- source: US4806001A
- example: Embodiment 19, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 7 elements and 2 aspheric surfaces. The focal length is 1 mm at f/3, with a half field of 55
degrees.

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
- Half field: 55.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.9397 | 0.3772 | 1.883 / 40.78 | element 1, asphere |
| 2 | 0.7949 | 0.6186 | air |  |
| 3 | 6.9234 | 0.264 | 1.7725 | element 2 |
| 4 | 4.1093 | 0.9559 | air |  |
| 5 | 2.7606 | 0.5281 | 1.72825 / 28.46 | element 3 |
| 6 | -2.2016 | 0.0754 | air |  |
| 7 | infinity | 0.3167 | air | stop |
| 8 | 17.2715 | 0.8298 | 1.58913 / 60.97 | element 4 |
| 9 | -0.8495 | 0.3018 | 1.80518 / 25.43 | element 5 |
| 10 | -2.4692 | 0.0754 | air |  |
| 11 | infinity | 0.3772 | 1.53172 / 48.9 |  |
| 12 | infinity | 0.0754 | air |  |
| 13 | 2.1704 | 0.6312 | 1.6516 / 58.52 | element 6 |
| 14 | -23.8501 | 0.3103 | air |  |
| 15 | -1.5651 | 0.2263 | 1.84666 / 23.78 | element 7 |
| 16 | -5.0483 | 0.3163 | air | asphere |
| 17 | infinity | 0.7544 | 1.54869 / 45.55 |  |
| 18 | infinity | -0.087137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 2.5038E-02 | 4.5776E-03 |
| 16 | 0 | 2.3705E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 19 in text.md |
| bf | paraxial focus from the last surface with power |  | 8.594 | mm | 0.0344 | printed | lens table of Embodiment 19 in text.md |
| ih | image height of the chief ray, magnitude | 55.0 deg | 1.204 | mm | 0.0241 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.983563), `ih`
  (calculated 1.16217). The patent means something else, or the number was misread.
