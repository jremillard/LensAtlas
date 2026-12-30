# Endoscope objective, 5 elements, 1 mm, f/7.06

- lens: US8098441B2/embodiment-9
- source: US8098441B2
- example: Embodiment 9, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 7.06
- half_field_deg: 77.22
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Objective lens for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/7.06,
with a half field of 77.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.225 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.0788 | 0.4697 | 1.88815 / 40.76 | element 1 |
| 2 | 0.7513 | 0.5966 | air |  |
| 3 | 37.936 | 1.0292 | 1.93429 / 18.9 | element 2 |
| 4 | -20.8171 | 0.0843 | air |  |
| 5 | infinity | 0.0723 | air | stop |
| 6 | 16.5048 | 1.4805 | 1.81078 / 40.88 | element 3 |
| 7 | -1.7275 | 0.1204 | air |  |
| 8 | 5.0185 | 1.2405 | 1.68082 / 55.34 | element 4 |
| 9 | -1.1734 | 0.3734 | 1.85504 / 23.78 | element 5 |
| 10 | -4.8178 | 0.9778 | air |  |
| 11 | infinity | 1.7298 | 1.51825 / 64.14 |  |
| 12 | infinity | 0 | air |  |
| 13 | infinity | -0.109125 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.124 | mm | 0.0085 | printed | lens table of Embodiment 9 in text.md |
| ih | image height of the chief ray, magnitude | 77.225 deg | 1.155 | mm | 0.0231 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 2.00801). The
  patent means something else, or the number was misread.
