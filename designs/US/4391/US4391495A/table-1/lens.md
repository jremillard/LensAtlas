# Simulator eyepiece of five Fresnel lenses with a liquid, 614 mm

- lens: US4391495A/table-1
- source: US4391495A
- example: Table 1
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 614.27
- wavelength_um: 0.5876
- reading: AI

## Description

A window of five flat Fresnel lenses in front of a television tube. It lets a pilot in a flight
simulator see the picture far away, with both eyes, through a pupil 30 cm wide. Between two of the
lenses is a thin layer of liquid with another color spread, which corrects the colors. Full lenses
of this size would be far too heavy. All five grooved faces have aspheric slopes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 304.8.
- Field: not given in the text.
- Image: surface 11, sphere with the radius 1033.78.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12.065 | 1.4917/57.17 | S10 |
| 2 | -466.2678 | 1.27 | air | S9, Fresnel surface, asphere |
| 3 | 859.6884 | 12.065 | 1.4917/57.17 | S8, Fresnel surface, asphere |
| 4 | infinity | 12.7 | air | S7 |
| 5 | infinity | 12.065 | 1.4917/57.17 | S6 |
| 6 | -236.9566 | 1.27 | 1.53326/32.96 | S5, Fresnel surface, liquid behind it, asphere |
| 7 | 236.9566 | 12.065 | 1.4917/57.17 | S4, Fresnel surface, asphere |
| 8 | infinity | 552.196 | air | S3 |
| 9 | infinity | 12.065 | 1.4917/57.17 | S2 |
| 10 | -316.4332 | 132.7658 | air | S1, Fresnel surface, asphere |
| 11 | 1033.78 |  |  | screen of the television tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.08977 | 1.1414491E-09 | -9.6516567E-15 | 2.1890652E-20 | 1.0449346E-26 |
| 3 | -59.6947 | -2.0910701E-09 | 4.9917056E-15 | -1.8047121E-20 | 4.555331E-26 |
| 6 | -5.349 | -3.9532219E-10 | 1.4244612E-14 | -6.4169935E-20 | 1.1468091E-25 |
| 7 | -5.349 | 3.9531853E-10 | -1.4244612E-14 | 6.4169935E-20 | -1.1468091E-25 |
| 10 | -3.73824 | 1.6400375E-09 | -3.8914129E-15 | -9.1893178E-21 | 4.7754644E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 614.27 | mm | 2.46 | printed | table 1, 24.184 inches |
| bfl | back focal length |  | 132.77 | mm | 0.531 | printed | table 1, 5.227 inches |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints inches. All lengths and aspheric terms are changed to mm here.
- The table of the patent runs from the tube to the eye, and its radii are positive if the center is
  on the side of the tube. Here it runs from the eye, so the signs stay. The remarks have the
  surface numbers of the patent.
- The table of the aspheres names a surface S2, but S2 is flat. The terms belong to S1, the grooved
  face of the first lens.
- Stop: the eye. Its distance is not printed.
- A Fresnel lens has flat rings with the slope of the curved surface. The table gives the shape of
  that surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
