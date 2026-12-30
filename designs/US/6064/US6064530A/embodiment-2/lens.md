# Eyepiece, 3 elements, 22.28 mm

- lens: US6064530A/embodiment-2
- source: US6064530A
- example: Embodiment 2, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 22.28
- f_number: not given
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Eyepiece system with positive
meniscus lens on object side". It has 3 elements and one aspheric surface. The focal length is 22.28
mm, with a half field of 35.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -981.539 from surface 1. It is a virtual one: the light runs towards it.
- Stop: 18.461 in front of surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.963 | 2.5 | 1.76182 / 26.6 | element 1 |
| 2 | 13.822 | 8 | 1.6968 / 55.5 | element 2 |
| 3 | -26.684 | 5.13 | air |  |
| 4 | -20.855 | 5.5 | 1.49176 / 57.4 | element 3, asphere |
| 5 | -14.429 | 12.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -1.365E-04 | 5.879E-07 | -5.414E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.28 | mm | 0.0891 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial image from the last surface of the table |  | 12.46 | mm | 0.0498 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The table is written from the eye to the picture. The eye is the stop. The picture is seen at -1
  dioptre, that is 1000 mm in front of the eye: with this distance the printed space behind the last
  surface comes out.
