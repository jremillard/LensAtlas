# Image reading lens for a scanner, 4 elements, 32.9 mm, f/6.5

- lens: US7397620B2/example-1
- source: US7397620B2
- example: Numerical example 1, tables 1 and 2 in text.md
- type: document scanner lens
- elements: 4
- surfaces: sphere, toroid or cylinder, even asphere
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 32.9
- f_number: 6.5
- half_field_deg: 27.5
- magnification: -0.189
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Canon that images a line of an original of 216 mm width on the sensor of a scanner. The
first three elements have round faces. The last one is made of plastic; the radius of its faces
across the line changes from the middle to the ends, which flattens the image in both directions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the line of the sensor, x across it.
- Toroid: the first radius is along the line (y), the second across it (x). The terms of the
  aspheric table are for the curve along the line, with r = y.
- The radius across the line changes along it: r(y) = r (1 + D2 y² + D4 y⁴ + D6 y⁶ + D8 y⁸ + D10
  y¹⁰). It is measured in the plane that contains the normal of the curve along the line. The radius
  cell has r, the value on the axis. The patent calls these terms E2 to E10.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1. The original lies on the contact glass.
- Stop: surface 5, 4.20 in diameter.
- F-number 6.5 (focal length divided by entrance pupil diameter).
- Field: object heights up to 108.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | 1.516 / 64.14 | contact glass |
| 2 | sphere | infinity | 202.364 | air |  |
| 3 | sphere | 10.798 | 3.367 | 1.697 / 55.53 | element 1 |
| 4 | sphere | 22.98 | 1.14 | air |  |
| 5 | sphere | infinity | 0.417 | air | stop |
| 6 | sphere | -33.062 | 0.844 | 1.689 / 31.07 | element 2 |
| 7 | sphere | 12.104 | 0.406 | air |  |
| 8 | sphere | 21.425 | 4.755 | 1.786 / 44.2 | element 3 |
| 9 | sphere | -21.425 | 3.6 | air |  |
| 10 | toroid | y: -13.051, x: -13.051 | 1.855 | 1.530 / 55.8 | element 4 |
| 11 | toroid | y: -15.217, x: -15.217 | 27.642 | air |  |
| 12 | sphere | infinity | 0.7 | 1.516 / 64.14 | cover glass |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -6.556 | -3.964E-04 | 1.011E-06 | -6.217E-08 | 7.351E-10 |
| 11 | -3.95 | -1.469E-04 | -1.644E-06 | 3.185E-09 | -3.429E-11 |

Change of the radius across the line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 10 | 0.00479 | -6.606E-04 | 1.638E-05 | -3.672E-07 | 6.724E-09 |
| 11 | 0.006799 | -4.661E-04 | 6.402E-06 | -1.093E-07 | 1.808E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.9 | mm | 0.1 | printed | table 1 in text.md |
| m | magnification | paraxial | -0.189 |  | 0.001 | printed | table 1 in text.md, printed without sign |
| w | angle of the ray through the middle of the stop | point of the original at 108 mm | 27.5 | deg | 0.6 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no distance from the contact glass to the lens and none from the lens to the
  sensor. They were calculated from the printed magnification: 202.364 mm of air in front of surface
  3, 27.642 mm behind surface 11, with the paraxial image on the sensor.
- Check with a ray trace that includes all terms, from the middle of the original to 108 mm beside
  it: along the line the focus is 0.09 mm in front of the sensor to 0.00 mm behind it, across the
  line 0.24 mm in front to 0.00 mm behind. The image of the point at 108 mm lies 20.38 mm from the
  middle; 20.41 mm is the magnification times 108 mm.
- The diameter of the stop, 4.20 mm, was calculated from the focal length and the F-number.
- B4 of the second face of the last element is printed "-1469E-04", without its point. D4, which has
  the same value in all other columns, is -1.469E-04. So -1.469E-04 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
