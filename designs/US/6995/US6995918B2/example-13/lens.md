# Lithography lens with four mirrors on one axis for 157 nm, 5 times smaller, NA 0.6

- lens: US6995918B2/example-13
- source: US6995918B2
- example: Example 13, Table 13, FIG. 20, in text.md
- type: lithography, mirrors and lenses
- elements: 9
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Four mirrors and 5 lenses of calcium fluoride stand on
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

- Object at a distance of 385.595 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.12.
- Field: image heights up to 13.65.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -459.459 | -335.573 | mirror | concave mirror |
| 2 | even asphere | 3067.293 | 748.381 | mirror | concave mirror |
| 3 | even asphere | -739.933 | -391.713 | mirror | concave mirror |
| 4 | even asphere | -573.829 | 392.713 | mirror | convex mirror |
| 5 | sphere | infinity | 60 | air | stop |
| 6 | sphere | -130.197 | 54.213 | CaF2 |  |
| 7 | even asphere | -119.178 | 0.1 | air |  |
| 8 | even asphere | 117.405 | 51.99 | CaF2 |  |
| 9 | sphere | 519.563 | 6.291 | air |  |
| 10 | even asphere | 78.099 | 41.649 | CaF2 |  |
| 11 | sphere | 1057.227 | 0.1 | air |  |
| 12 | sphere | 1050.175 | 15 | CaF2 |  |
| 13 | even asphere | 87.469 | 11.904 | air |  |
| 14 | even asphere | 326.92 | 29.31 | CaF2 |  |
| 15 | sphere | -1292068.739 | 30 | air |  |
| 16 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 2.151232 | 2.07485E-08 | 1.028497E-12 | 1.000198E-16 | -1.543777E-20 | 3.311515E-24 | -2.995664E-28 |
| 2 | 1.565028 | -1.030439E-08 | -8.656324E-14 | 1.01772E-17 | -3.830427E-21 | 5.161873E-25 | -2.729459E-29 |
| 3 | -0.1579007 | -1.873321E-10 | -2.793967E-16 | -3.56454E-21 | 7.688159E-26 | -1.127394E-30 | 7.746168E-36 |
| 4 | -1.552277 | -9.150769E-09 | -8.581363E-14 | -1.464695E-17 | 2.978012E-21 | -3.412103E-25 | 1.755156E-29 |
| 7 | 0 | -1.11332E-08 | 6.313114E-12 | -4.925043E-16 | 6.437342E-20 | -4.171136E-24 | 1.891343E-28 |
| 8 | 0 | 5.404994E-09 | -2.805582E-12 | 1.463407E-16 | -4.789462E-20 | 4.264568E-24 | -3.356973E-28 |
| 10 | 0 | -1.606239E-07 | 1.691804E-12 | -2.762745E-15 | 1.781576E-19 | -4.525225E-23 | -2.84683E-28 |
| 13 | 0 | 2.498212E-07 | 1.350239E-11 | 2.359108E-14 | 5.612084E-19 | -2.105753E-21 | 1.040548E-24 |
| 14 | 0 | 4.979099E-07 | -1.344689E-10 | 4.588479E-14 | -2.537504E-17 | 7.650574E-21 | -1.459197E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 30 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: the image is sharp on the axis, but the blur is 3.5 micrometers at the edge of the
  field against 0.3 elsewhere. A number that acts only there must have a misprint; it could not be
  found from the text.
- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 10.24 to 13.65 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.07 wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
