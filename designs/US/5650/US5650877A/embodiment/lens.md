# Projection lens for chip making with a half-silvered mirror, 193 nm, 10x, NA 0.6

- lens: US5650877A/embodiment
- source: US5650877A
- example: Tables 1 and 2, in text.md
- type: lithography, mirrors and lenses
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: refractive index
- configurations: 1
- object: finite
- magnification: -0.1
- numerical_aperture: 0.6
- wavelength_um: 0.1933
- reading: AI

## Description

A small projection lens by Phillips, Jr. for making chips with 193 nm light. Most of the power comes
from two mirror faces on one block of glass, so it tolerates a laser with a wide range of colors.
The light passes a half-silvered face, returns from the curved back, and leaves through a hole in
it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 492.0402 from surface 1.
- Stop: surface 5.
- Aperture: numerical aperture 0.6. It is the one on the side of the image.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 77.9574 | 9.7738 | 1.5603 | element 44 |
| 2 | sphere | 297.6566 | 0.4 | air |  |
| 3 | sphere | 49.2496 | 8 | 1.5603 | element 46 |
| 4 | sphere | 38.8156 | 22.8357 | air |  |
| 5 | sphere | infinity | 10 | air | stop, element 72 |
| 6 | sphere | infinity | 5 | 1.5603 | plate 48 |
| 7 | even asphere | -6289.704 | 16.158 | air |  |
| 8 | sphere | -37.1784 | 9 | 1.5603 | element 50 |
| 9 | sphere | -43.959 | 0.5 | air |  |
| 10 | sphere | -70.5974 | 25.7923 | 1.5603 | element 52, half-silvered face, passed |
| 11 | even asphere | -71.16425 | -25.7923 | mirror | back of element 52, ring mirror |
| 12 | sphere | -70.5974 | 25.7923 | mirror | half-silvered face, reflected |
| 13 | even asphere | -71.16425 | 2.5 | air | hole of 6 mm in the ring mirror |
| 14 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 2.4964E-07 | -1.5511E-10 | 5.5612E-14 | -1.849E-16 |
| 11 | 0 | -6.4218E-10 | -8.7217E-13 | -8.7864E-16 | 7.1696E-19 |
| 13 | 0 | -6.4218E-10 | -8.7217E-13 | -8.7864E-16 | 7.1696E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.1 |  | 0.0004 | printed | Tables 1 and 2, in text.md |
| bf | paraxial image behind the last surface |  | 2.5 | mm | 0.02 | printed | Tables 1 and 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The block with the two mirror faces is one part. Its front face stands in the table twice, its
  back face too, because the light meets them twice.
- Ray trace: the light on the axis comes together within 0.04 wavelengths at a numerical aperture of
  0.6, and the magnification is -0.1000. So the whole table is right.
- A small dark spot on the plate blocks the light that would go straight through the hole. It covers
  about 10 percent of the pupil diameter.
- The aspheric surfaces are printed as curvatures: -1.5899E-04 and -1.4052E-02. They were turned
  into radii.
- The table was read by an AI from the text of the patent and traced before it was taken.
