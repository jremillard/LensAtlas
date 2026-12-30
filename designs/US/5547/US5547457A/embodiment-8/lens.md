# Endoscope objective, 6 elements, 1.019 mm, f/4.25

- lens: US5547457A/embodiment-8
- source: US5547457A
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.019
- f_number: 4.25
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 6 elements with spherical surfaces only. The focal length is 1.019 mm at f/4.25.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4205 | 1.84738 / 23.86 | element 1 |
| 2 | 0.9715 | 0.5698 | air |  |
| 3 | 1.431 | 0.8199 | 1.84738 / 23.86 | element 2 |
| 4 | infinity | 0.5359 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 6.1696 | 0.5205 | 1.5163 / 64.46 | element 3 |
| 7 | infinity | 0.3108 | air |  |
| 8 | infinity | 0.4707 | 1.84738 / 23.86 | element 4 |
| 9 | -4.7539 | 0.1973 | air |  |
| 10 | 1.7755 | 0.8298 | 1.61222 / 58.14 | element 5 |
| 11 | -0.8794 | 0.3176 | 1.84738 / 23.86 | element 6 |
| 12 | -1.6511 | 0.3899 | air |  |
| 13 | infinity | 0.6431 | 1.5163 / 64.46 |  |
| 14 | infinity | -0.04249 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.019 | mm | 0.006 | printed | lens table of Embodiment 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.057 | mm | 0.006 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated -0.04249). The
  patent means something else, or the number was misread.
