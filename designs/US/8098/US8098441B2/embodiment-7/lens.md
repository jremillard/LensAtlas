# Endoscope objective, 5 elements, 1 mm, f/6.27

- lens: US8098441B2/embodiment-7
- source: US8098441B2
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 6.27
- half_field_deg: 80.89
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Objective lens for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/6.27,
with a half field of 80.89 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 7.8 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.8907 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.0938 | 0.4642 | 1.88815 / 40.76 | element 1 |
| 2 | 0.8419 | 0.722 | air |  |
| 3 | 21.1224 | 0.9523 | 1.81078 / 40.88 | element 2 |
| 4 | -7.1625 | 0.1071 | air |  |
| 5 | infinity | 0.0311 | air | stop |
| 6 | infinity | 1.7138 | 1.81078 / 40.88 | element 3 |
| 7 | -1.8911 | 0.119 | air |  |
| 8 | 4.4723 | 1.2261 | 1.73234 / 54.68 | element 4 |
| 9 | -1.3127 | 0.369 | 1.93429 / 18.9 | element 5 |
| 10 | -6.3088 | 0.99 | air |  |
| 11 | infinity | 1.62 | 1.51825 / 64.14 |  |
| 12 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.00001 | mm | 0.006 | printed | lens table of Embodiment 7 in text.md |
| ih | image height of the chief ray, magnitude | 80.8907 deg | 1.142 | mm | 0.0228 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed back focus 2.059 (plates counted as thickness / index) is that of the object at 7.8.
  It agrees with the table: the image falls on the last surface to 0.02 mm. For an object at
  infinity it lies about 0.11 mm in front of it.
