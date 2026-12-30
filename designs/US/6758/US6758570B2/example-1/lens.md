# Folded camera lens in one prism with crossing light paths, 20.8 x 11.8 degrees, example 1

- lens: US6758570B2/example-1
- source: US6758570B2
- example: Numerical Example 1
- type: camera lens
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 11.9
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens made from a single block of plastic. The light goes in through one curved face, is
reflected by three free-form mirrors inside, and comes out through another face onto the sensor.
The paths cross inside the block, which keeps it small. A first picture is formed inside between
two of the mirrors. By Canon, from the patent "Reflective optical element, reflective optical
system, image display system, and finder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Yi, Zi and an angle θi, from the middle of the
  stop. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients Cnm, with n the power of x and m the power
  of y (C02 is y², C20 is x²).
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 5.9), (0, -5.9), (10.4, 0), (10.4, 5.9),
  (10.4, -5.9).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 16 | air | stop, surface R0 in the patent |
| 2 | XY polynomial | infinity | 14 | 1.52996 / 55.8 | surface R1 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -13.4554055 | mirror | mirror inside the prism, surface R2 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 15.4533458 | mirror | mirror inside the prism, surface R3 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -17.3077776 | mirror | mirror inside the prism, surface R4 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | -0.45 | air | surface R5 in the patent |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0204814 | -0.0153043 | 0.0113348 | -0.0282257 |
| x^0 y^2 | -0.00361773 | -0.015744 | 0.00810265 | -0.0302067 |
| x^2 y^1 | 2.229580E-04 | 1.576740E-04 | 0.0019152 | -1.326510E-04 |
| x^0 y^3 | -0.00130274 | 6.397880E-05 | 7.124430E-04 | 1.193920E-04 |
| x^4 y^0 | 2.567380E-05 | 8.282430E-06 | 1.023400E-04 | -2.305470E-05 |
| x^2 y^2 | 3.108660E-05 | -7.643310E-06 | 2.665820E-04 | -3.871760E-05 |
| x^0 y^4 | 1.434210E-04 | 2.195510E-06 | 8.290730E-05 | -8.897200E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -16 | 0 | 0 | decenter first |
| 5 | 0 | -3.8607464 | -36.5 | 0 | 0 | decenter first |
| 7 | 0 | 5.7822922 | -29 | 0 | 0 | decenter first |
| 9 | 0 | -2.5866647 | -8.5 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h_R2 | width of the light on R2, in the plane of the drawing | fields (0, 5.9) and (0, -5.9), full stop | 11.23 | mm | 0.15 | printed | text, maximum effective diameter ea |
| h_R3 | width of the light on R3, in the plane of the drawing | fields (0, 5.9) and (0, -5.9), full stop | 3.07 | mm | 0.1 | printed | text, minimum effective diameter |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The angles θ of the patent count counterclockwise. The light first runs along z.
- Check: the full beam meets within 38 to 89 um (rms diameter) over the field; the picture is
  about 4.3 x 2.4 mm. No change of a single printed digit makes it clearly sharper, so the table
  is used as printed.
- C20 of R1 is printed "2.04814-e02" and read as 2.04814e-02.
- Focal length: not printed. About 11.7 mm in this trace, F/1.9.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
