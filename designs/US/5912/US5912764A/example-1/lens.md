# Endoscope lens with a freeform prism, 80 x 80 degrees, example 1

- lens: US5912764A/example-1
- source: US5912764A
- example: Example 1, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 2.89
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
  of the first face of the prism. The shifts, tilts and distances here were calculated from these
  numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_5 = y², C_7 = x², C_8 = y³, C_10 = x²y,
  C_12 = y⁴, C_14 = x²y², C_16 = x⁴.
- Field (x, y): a point of the object, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 11 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.01349.
- Fields, object height in mm as (x, y): (0, 0), (0, 9.23), (0, -9.23), (9.23, 0), (9.23, 9.23),
  (9.23, -9.23). That is 40 degrees seen from the front surface.
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.883 / 40.8 | surface 1 in the patent |
| 2 | sphere | 2.622 | 0.2 | air | surface 2 in the patent |
| 3 | XY polynomial | infinity | 4.4 | 1.883 / 40.8 | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -2.8744385 | mirror | stop, mirror inside the prism, surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 3.6955181 | mirror | mirror inside the prism, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | air | surface 6 in the patent |
| 10 | sphere | infinity | -0.2 | air | surface 7 in the patent |
| 11 | sphere | infinity | -0.4 | 1.51633 / 64.1 | surface 8 in the patent |
| 12 | sphere | infinity | -0.03 | air | surface 9 in the patent |
| 13 | sphere | infinity | -1.1 | 1.51633 / 64.1 | surface 10 in the patent |
| 14 | sphere | infinity | -0.1 | air | surface 11 in the patent |
| 15 | sphere | -5.936 | -1.08 | 1.72916 / 54.7 | surface 12 in the patent |
| 16 | sphere | infinity | -1.9 | 1.51633 / 64.1 | surface 13 in the patent |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.025307 | -0.024922 | 0.027094 | 0.03982 |
| x^0 y^2 | 0.1893 | 0.082877 | 0.067185 | -0.066602 |
| x^2 y^1 | -0.02573 | -0.0091946 | -0.0063609 | -0.040535 |
| x^0 y^3 | -0.0031369 | 0.0094201 | 0.0020355 | -0.011674 |
| x^4 y^0 | 0.0046789 | -0.0023717 | -0.0021334 | -0.0031645 |
| x^2 y^2 | 0.029356 | -0.0039128 | 4.696400E-04 | -0.01603 |
| x^0 y^4 | 2.739100E-04 | -0.0045614 | 2.969300E-04 | 0.0043577 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 6 | 0 | 1.1906314 | 45 | 0 | 0 | decenter first |
| 8 | 0 | -1.5307337 | -157.5 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The stop is one of the curved faces of the prism, as the patent marks it ("diaphragm plane").
- The patent prints 2.9693 x 10^-1 for C_12 of surface shape (3). That is far too strong for the
  small prism, and no light gets through. With 10^-4 instead of 10^-1 it is sharp; a 4 was
  probably read as a 1. (10^-3 or 10^-5 would do as well; the term is too small to tell.) In
  example 5 the same misprint can be proven: only 10^-4 gives a perfect picture (0.01 mm).
- The last term of the reflecting surfaces is printed as C_15 (x³y). The other examples have C_16
  (x⁴) in this place, and C_15 would break the symmetry, so x⁴ is used.
- In surface shape (3) the term between C_12 and the last one is printed as C_11; C_14 (x²y²) is
  used.
- Check: rays with the printed aperture (NA 0.01349 at the object) through the stop were traced to
  the image for all fields. They meet within 0.015 to 0.036 mm (rms diameter).
- Focal length: the patent prints none for the whole lens. 2.89 mm in x and 3.44 mm in y was
  traced with rays close to the middle ray.
- The image height is not printed; in this model it is about 1.2 mm in x and in y for the largest
  object height.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
