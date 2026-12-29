# Camera lens, 2 elements, 5 mm, f/10

- lens: US10587786B2/example-3
- source: US10587786B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 10
- half_field_deg: 11.59
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NIKON CORPORATION from the patent "Imaging device, imaging optical system, method
for manufacturing imaging device, and imaging method". It has 2 elements with spherical surfaces
only. The focal length is 5 mm at f/10.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.59 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -10, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 3.3194 | 1.7 | 1.65844 / 50.84 | element 1 |
| 3 | -2.1131 | 0.5 | 1.7552 / 27.57 | element 2 |
| 4 | -14.8694 | 3.65 | air |  |
| 5 | infinity | 0.10277 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 3.75277 | mm | 0.015 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: curved image surface.
- Printed image heights: YO = 1 mm for the imaging optical system, YM = 4.05 mm for the image pickup
  surface (the lens is shifted across it); no field angle is printed.
- Field: the plots of the patent are labelled up to this angle.
