# Endoscope lens with a freeform prism, 80 x 80 degrees, example 5

- lens: US5912764A/example-5
- source: US5912764A
- example: Example 5, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 3.2
- wavelength_um: 0.58756
- reading: AI

## Description

The lens at the tip of an endoscope that looks 80 degrees wide in both directions. A negative lens
in front spreads the view, and a glass prism with free curved faces folds the light by reflection
and forms the picture on a small sensor. The curved mirrors carry most of the power, so there is
little color error. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of the curved surfaces as X, Y, Z and an angle alpha, from the center
  of the first surface. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_5 = y², C_7 = x², C_8 = y³, C_10 = x²y,
  C_12 = y⁴, C_14 = x²y², C_16 = x⁴.
- Field (x, y): a point of the object, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 11 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.01349.
- Fields, object height in mm as (x, y): (0, 0), (0, 9.23), (0, -9.23), (9.23, 0), (9.23, 9.23),
  (9.23, -9.23). That is 40 degrees seen from the front surface.
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.13 | 1.883 / 40.78 | surface 1 in the patent |
| 2 | sphere | 2.273 | 0.894 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 0.8988526 | 1.8061 / 40.95 | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -1.298104 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 1.7739065 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 1.9359139 | air | stop, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | 1 | air | surface 7 in the patent |
| 13 | sphere | infinity | 0.4 | 1.5163 / 64.15 | surface 8 in the patent |
| 14 | sphere | infinity | 0.03 | air | surface 9 in the patent |
| 15 | sphere | infinity | 1.1 | 1.5163 / 64.15 | surface 10 in the patent |
| 16 | sphere | infinity | 0.1 | air | surface 11 in the patent |
| 17 | sphere | 4.776 | 1.08 | 1.7292 / 54.68 | surface 12 in the patent |
| 18 | sphere | infinity | 1.9 | 1.5163 / 64.15 | surface 13 in the patent |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.005706 | -0.012604 | -0.005706 | -0.18856 |
| x^0 y^2 | 0.022791 | 0.030086 | 0.022791 | -0.13766 |
| x^2 y^1 | 0.003254 | 0.0045508 | 0.003254 | 0.0026916 |
| x^0 y^3 | 0.0013787 | 0.0069673 | 0.0013787 | -0.013375 |
| x^4 y^0 | -6.501500E-04 | 0.0027656 | -6.501500E-04 |  |
| x^2 y^2 | 0.0025853 | 0.010177 | 0.0025853 |  |
| x^0 y^4 | 6.038800E-04 | 0.0046048 | 6.038800E-04 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.274 | -7.63 | 0 | 0 | decenter first |
| 5 | 0 | 1.1891834 | -23.47 | 0 | 0 | decenter first |
| 7 | 0 | -0.7328157 | 23.47 | 0 | 0 | decenter first |
| 9 | 0 | -2.3483228 | 53.33 | 0 | 0 | decenter first |
| 11 | 0 | 0.0236528 | -0.7 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The stop is one of the curved faces of the prism, as the patent marks it ("diaphragm plane").
- The patent prints 6.0388 x 10^-1 for C_12 of surface shape (1). That is far too strong for the
  small prism, and no light gets through. With 10^-4 instead of 10^-1 it is sharp; a 4 was
  probably read as a 1.
- Check: rays with the printed aperture (NA 0.01349 at the object) through the stop were traced to
  the image for all fields. They meet within 0.003 to 0.011 mm (rms diameter).
- Focal length: the patent prints none for the whole lens. 3.20 mm in x and 3.17 mm in y was
  traced with rays close to the middle ray.
- The image height is not printed; in this model it is about 1.2 mm in x and in y for the largest
  object height.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
