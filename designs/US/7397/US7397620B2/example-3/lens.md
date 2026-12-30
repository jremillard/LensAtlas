# Image reading lens for a scanner, 4 elements, 24.3 mm, f/5

- lens: US7397620B2/example-3
- source: US7397620B2
- example: Numerical example 3, tables 5 and 6 in text.md
- type: document scanner lens
- elements: 4
- surfaces: sphere, toroid or cylinder, even asphere
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 24.3
- f_number: 5
- half_field_deg: 26.2
- magnification: -0.124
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
- Stop: surface 5, 3.89 in diameter.
- F-number 5 (focal length divided by entrance pupil diameter).
- Field: object heights up to 108.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | 1.516 / 64.14 | contact glass |
| 2 | sphere | infinity | 215.327 | air |  |
| 3 | sphere | 8.608 | 3.715 | 1.697 / 55.53 | element 1 |
| 4 | sphere | 17.666 | 0.425 | air |  |
| 5 | sphere | infinity | 0.36 | air | stop |
| 6 | sphere | -22.695 | 0.846 | 1.689 / 31.07 | element 2 |
| 7 | sphere | 8.991 | 0.271 | air |  |
| 8 | sphere | 16.255 | 2.59 | 1.786 / 44.2 | element 3 |
| 9 | sphere | -16.255 | 3.778 | air |  |
| 10 | toroid | y: -14.164, x: -14.164 | 2.026 | 1.530 / 55.8 | element 4 |
| 11 | toroid | y: -13.438, x: -13.438 | 17.088 | air |  |
| 12 | sphere | infinity | 0.7 | 1.516 / 64.14 | cover glass |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -11.86 | -5.582E-04 | -9.898E-07 | 3.649E-08 | 3.289E-09 |
| 11 | -2.181 | -1.448E-04 | -6.752E-06 | 6.744E-08 | 0 |

Change of the radius across the line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 10 | -0.007591 | 5.59E-04 | -9.705E-05 | 3.899E-06 | -1.492E-08 |
| 11 | 4.155E-04 | -3.695E-04 | 1.125E-05 | -9.478E-07 | 2.589E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.3 | mm | 0.1 | printed | table 5 in text.md |
| m | magnification | paraxial | -0.124 |  | 0.001 | printed | table 5 in text.md, printed without sign |
| w | angle of the ray through the middle of the stop | point of the original at 108 mm | 26.2 | deg | 0.6 | printed | table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no distance from the contact glass to the lens and none from the lens to the
  sensor. They were calculated from the printed magnification: 215.327 mm of air in front of surface
  3, 17.088 mm behind surface 11, with the paraxial image on the sensor.
- Check with a ray trace that includes all terms, from the middle of the original to 108 mm beside
  it: along the line the focus is 0.17 mm in front of the sensor to 0.06 mm behind it, across the
  line 0.23 mm in front to 0.09 mm behind. The image of the point at 108 mm lies 13.36 mm from the
  middle; 13.39 mm is the magnification times 108 mm.
- The diameter of the stop, 3.89 mm, was calculated from the focal length and the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
