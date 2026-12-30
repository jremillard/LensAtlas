# Endoscope objective, 5 elements, 1 mm

- lens: US5936778A/example-1
- source: US5936778A
- example: Example 1 (Table 1) in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 60.275
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Fuji Photo Optical Co., Ltd. from the patent "Objective lens for
endoscope". It has 5 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 60.275 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.5149 from surface 1.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 60.275 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4257 | 1.883 / 41 | element 1 |
| 2 | 0.9977 | 0.2271 | air |  |
| 3 | 3.5535 | 0.4257 | 1.62041 / 60.3 | element 2 |
| 4 | 1.1041 | 0.965 | air |  |
| 5 | infinity | 0.0568 | air | stop |
| 6 | infinity | 1.334 | 1.62041 / 60.3 | element 3 |
| 7 | -1.3524 | 0.1419 | air |  |
| 8 | 12.6871 | 1.2347 | 1.62041 / 60.3 | element 4 |
| 9 | -1.1041 | 0.4967 | 1.84666 / 23.8 | element 5 |
| 10 | -2.6978 | 0.45 | air |  |
| 11 | infinity | 4.9665 | 1.53996 / 59.7 |  |
| 12 | infinity | -0.0003687322 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 1 (Table 1) in text.md |
| ih | image height of the chief ray, magnitude | 60.275 deg | 0.92 | mm | 0.015 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The last thickness is calculated from it.
- The printed back focus of 3.567 is the paraxial focus behind surface 10 with the glass block
  replaced by air. It follows from the table.
- The text of the patent prints 12deg 33' for the angle of view. It is 120deg 33': the image size
  then follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
