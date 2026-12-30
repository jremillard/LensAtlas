# Lithography lens with four mirrors on one axis for 157 nm, 4 times smaller, NA 0.6

- lens: US6995918B2/example-15
- source: US6995918B2
- example: Example 15, Table 15, FIG. 22, in text.md
- type: lithography, mirrors and lenses
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Four mirrors and 8 lenses of calcium fluoride stand on
one straight axis. The field is an arc beside the axis, so the light passes beside the first mirror,
and no beam splitter is needed. An image is made on the way and focused on the wafer by the last
group of lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 50 from surface 1.
- Stop: surface 15.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.65.
- Image: surface 26, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 204.213 | 15.833 | CaF2 |  |
| 2 | even asphere | 3825.784 | 413.292 | air |  |
| 3 | even asphere | -106.572 | 15 | CaF2 |  |
| 4 | sphere | -857.552 | 17.304 | air |  |
| 5 | even asphere | -187.562 | -17.304 | mirror | concave mirror |
| 6 | sphere | -857.552 | -15 | CaF2 |  |
| 7 | even asphere | -106.572 | -408.626 | air |  |
| 8 | even asphere | -1909.161 | 951.629 | mirror | convex mirror |
| 9 | even asphere | -858.848 | -459.71 | mirror | concave mirror |
| 10 | even asphere | -214.544 | -26.074 | CaF2 |  |
| 11 | sphere | -423.622 | -4.701 | air |  |
| 12 | even asphere | -291.919 | 4.701 | mirror | convex mirror |
| 13 | sphere | -423.622 | 26.074 | CaF2 |  |
| 14 | even asphere | -214.544 | 400.01 | air |  |
| 15 | sphere | infinity | 59.759 | air | stop |
| 16 | even asphere | 424.663 | 15.005 | CaF2 |  |
| 17 | sphere | -637.707 | 0.101 | air |  |
| 18 | even asphere | 135.307 | 20.95 | CaF2 |  |
| 19 | sphere | 482.071 | 0.101 | air |  |
| 20 | even asphere | 86.18 | 31.425 | CaF2 |  |
| 21 | sphere | 180.516 | 9.606 | air |  |
| 22 | sphere | 108.812 | 15 | CaF2 |  |
| 23 | even asphere | 55.211 | 16.293 | air |  |
| 24 | even asphere | 82.713 | 23.334 | CaF2 |  |
| 25 | sphere | -343.416 | 36 | air |  |
| 26 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.845851E-08 | 3.480979E-12 | -2.192632E-16 | 2.652275E-20 | -1.461145E-23 | 1.281999E-27 |
| 2 | 0 | 1.287363E-07 | 5.2131E-12 | -3.909292E-16 | -2.757054E-20 | 0 | 0 |
| 3 | 0 | 5.511695E-08 | 2.742398E-12 | 2.976607E-16 | -8.135784E-20 | 3.995845E-23 | -2.211509E-27 |
| 5 | 0.9757356 | 2.245223E-08 | 4.96165E-13 | 4.876359E-17 | -9.218124E-21 | 3.224225E-24 | -1.287665E-28 |
| 7 | 0 | 5.511695E-08 | 2.742398E-12 | 2.976607E-16 | -8.135784E-20 | 3.995845E-23 | -2.211509E-27 |
| 8 | -0.2324211 | -3.741519E-09 | -2.965745E-14 | 3.165593E-19 | -1.721869E-22 | 1.248827E-26 | -4.508298E-32 |
| 9 | -0.135156 | -4.438792E-12 | 4.120307E-18 | 6.561688E-23 | 1.639361E-26 | -3.247603E-31 | 1.929812E-36 |
| 10 | 0 | 1.134555E-08 | -5.474633E-13 | -1.044929E-16 | 1.349222E-20 | -5.294016E-25 | -6.522725E-30 |
| 12 | 2.922694 | 2.32594E-08 | -2.396438E-13 | -1.043028E-16 | 2.382476E-20 | -1.683354E-24 | 3.41309E-29 |
| 14 | 0 | 1.134555E-08 | -5.474633E-13 | -1.044929E-16 | 1.349222E-20 | -5.294016E-25 | -6.522725E-30 |
| 16 | 0 | -5.99435E-08 | -4.756412E-12 | -8.685536E-17 | -1.026534E-19 | 2.849939E-23 | -2.173374E-27 |
| 18 | 0 | -8.29083E-08 | -4.98487E-12 | 1.936271E-15 | 8.131779E-21 | -3.631059E-23 | 2.226964E-27 |
| 20 | 0 | 4.860989E-08 | 1.213638E-11 | -2.550341E-15 | 9.673512E-20 | -3.275165E-23 | 5.637523E-27 |
| 23 | 0 | -4.300839E-07 | -3.408055E-11 | -3.710689E-15 | -2.158579E-18 | -3.457497E-21 | 4.90909E-25 |
| 24 | 0 | -3.101203E-07 | -4.766363E-11 | 1.545142E-15 | 1.795645E-20 | -1.908395E-21 | 8.087019E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 36 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 9.56 to 13.65 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
