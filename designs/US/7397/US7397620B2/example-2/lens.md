# Image reading lens for a scanner, 4 elements, 24.2 mm, f/5.5

- lens: US7397620B2/example-2
- source: US7397620B2
- example: Numerical example 2, tables 3 and 4 in text.md
- type: document scanner lens
- elements: 4
- surfaces: sphere, toroid or cylinder, even asphere
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 24.2
- f_number: 5.5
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
- Stop: surface 5, 3.50 in diameter.
- F-number 5.5 (focal length divided by entrance pupil diameter).
- Field: object heights up to 108.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.9 | 1.516 / 64.14 | contact glass |
| 2 | sphere | infinity | 215.45 | air |  |
| 3 | sphere | 8.738 | 4.09 | 1.697 / 55.53 | element 1 |
| 4 | sphere | 17.564 | 0.303 | air |  |
| 5 | sphere | infinity | 0.288 | air | stop |
| 6 | sphere | -21.224 | 0.8 | 1.689 / 31.07 | element 2 |
| 7 | sphere | 9.183 | 0.219 | air |  |
| 8 | sphere | 15.933 | 2.52 | 1.786 / 44.2 | element 3 |
| 9 | sphere | -15.933 | 3.58 | air |  |
| 10 | toroid | y: -16.473, x: -16.473 | 2.54 | 1.530 / 55.8 | element 4 |
| 11 | toroid | y: -15.479, x: -15.479 | 16.864 | air |  |
| 12 | sphere | infinity | 0.7 | 1.516 / 64.14 | cover glass |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -18.49 | -5.271E-04 | -4.644E-06 | 2.538E-07 | -1.408E-09 |
| 11 | -3.678 | -1.437E-04 | -7.176E-06 | 1.121E-07 | -9.097E-10 |

Change of the radius across the line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 10 | -0.01095 | 5.49E-04 | -7.879E-05 | 2.243E-06 | 2.723E-08 |
| 11 | -0.001037 | -2.666E-04 | 9.014E-06 | -1.022E-06 | 2.639E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.2 | mm | 0.1 | printed | table 3 in text.md, printed as 34.2 |
| m | magnification | paraxial | -0.124 |  | 0.001 | printed | table 3 in text.md, printed without sign |
| w | angle of the ray through the middle of the stop | point of the original at 108 mm | 26.2 | deg | 0.6 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no distance from the contact glass to the lens and none from the lens to the
  sensor. They were calculated from the printed magnification: 215.450 mm of air in front of surface
  3, 16.864 mm behind surface 11, with the paraxial image on the sensor.
- Check with a ray trace that includes all terms, from the middle of the original to 108 mm beside
  it: along the line the focus is 0.16 mm in front of the sensor to 0.00 mm behind it, across the
  line 0.20 mm in front to 0.03 mm behind. The image of the point at 108 mm lies 13.36 mm from the
  middle; 13.39 mm is the magnification times 108 mm.
- The diameter of the stop, 3.50 mm, was calculated from the focal length and the F-number.
- The focal length is printed as 34.2. The table gives 24.26 mm. Magnification 0.124, image height
  and half field of 26.2 degrees also belong to 24.2 mm, and example 3 with nearly the same numbers
  has 24.3. So the printed number is taken as a misprint of 24.2.
- The table was read by an AI from the text of the patent and traced before it was taken.
