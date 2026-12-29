# Endoscope objective, 2 elements, 1 mm, f/9.21

- lens: US5619380A/embodiment-2
- source: US5619380A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 9.21
- half_field_deg: 51.95
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co. Ltd. from the patent "Objective optical system for
endoscopes". It has 2 elements with spherical surfaces only. The focal length is 1 mm at f/9.21,
with a half field of 51.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1245 | 1.48749 / 70.2 | element 1 |
| 2 | 0.5962 | 0.1444 | air |  |
| 3 | infinity | 0.0399 | air | stop |
| 4 | -1.0447 | 0.429 | 1.7865 / 50 | element 2 |
| 5 | -0.4557 | 1.555129 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | -1.174 | mm | 0.00939 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | 0.7459 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| ih | image height of the chief ray, magnitude | 51.95 deg | 0.8203 | mm | 0.0164 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element1` (calculated -1.223),
  `f_element2` (calculated 0.778157). The patent means something else, or the number was misread.
