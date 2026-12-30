# Eyepiece, 3 elements, 22.29 mm

- lens: US6064530A/embodiment-3
- source: US6064530A
- example: Embodiment 3, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 22.29
- f_number: not given
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Eyepiece system with positive
meniscus lens on object side". It has 3 elements and one aspheric surface. The focal length is 22.29
mm, with a half field of 35.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -982.778 from surface 1. It is a virtual one: the light runs towards it.
- Stop: 17.222 in front of surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.036 | 8 | 1.6968 / 55.5 | element 1 |
| 2 | -14.612 | 2.5 | 1.76128 / 26.6 | element 2 |
| 3 | -59.538 | 4.073 | air |  |
| 4 | -42.264 | 5.5 | 1.49176 / 57.4 | element 3, asphere |
| 5 | -14 | 14.219 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -1.326E-04 | 2.173E-07 | -3.027E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.29 | mm | 0.0892 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial image from the last surface of the table |  | 14.219 | mm | 0.0569 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The table is written from the eye to the picture. The eye is the stop. The picture is seen at -1
  dioptre, that is 1000 mm in front of the eye: with this distance the printed space behind the last
  surface comes out.
