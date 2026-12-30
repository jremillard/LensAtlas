# Eyepiece of a helmet display with a diffractive element, example 2, 44.6 mm

- lens: US5661604A/example-2
- source: US5661604A
- example: Example 2
- type: head-mounted display
- elements: 2
- surfaces: sphere, mirror, tilted and decentered, diffractive
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 20.9
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head by Olympus, from the patent "Image display apparatus".
The eye looks through a lens with a half-transparent mirror at 45 degrees. The half mirror throws
the light of the eye onto a concave mirror, which sends it back through the half mirror to the
display. A diffractive element takes away the color fringes that the lens makes. The table runs
backwards, from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives an ordinary table with distances. The half mirror was put at 45 degrees here,
  as the text says, and the axes turn with it.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).
- Diffractive surface: it adds the optical path φ(r) = C2 r^2 + C4 r^4 + C6 r^6 + C8 r^8 + C10
  r^10 in mm at the design wavelength of 587.56 nm, first order. At another wavelength λ the path
  is φ λ / 587.56. A negative C2 focuses.

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 12.8), (0, -12.8), (17, 0), (17, 12.8), (17,
  -12.8).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20 | air | stop, pupil of the eye, surface 0 in the patent |
| 2 | sphere | 340.15056 | 4 | 1.5254 / 56.25 | surface 1 in the patent |
| 3 | sphere | -37.52897 | 12 | air | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | -9.1923882 | mirror | half-transparent mirror at 45 degrees, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | 199.58391 | 25 | mirror | concave mirror with the diffractive element, surface 5 in the patent, diffractive |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 6 | 0 | 9.1923882 | 45 | 0 | 0 | decenter first |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 7 | -6.719886E-04 | 1.909772E-06 | -1.352906E-08 | 4.574270E-11 | -5.800755E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance of the display from the last surface | the paraxial picture of a point 1 m in front of the eye | 25 | mm | 0.4 | printed | table of example 2 in text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints a focal length of 44.65 mm in the text; the table gives 44.63 mm. The proof of the table is the place
  of the display: it stands where the eye sees its picture about 1 m away (-1 dioptre), in all 20
  examples.
- The light passes the half mirror twice. Only the reflection has a row.
- The field of view is printed 34 x 25.6 degrees and the pupil 8 mm.
- The spots on the display (RMS diameter, pupil 8 mm) are 0.02 to 0.02 mm.
- Example 12 of the patent has the same numbers with the light folded the other way: first through
  the half mirror to the concave mirror, then sideways. It has no file of its own.
- The patent writes the diffractive element as a layer without thickness and with the index 1001
  in front of the mirror, passed once. Here it is written as optical path coefficients of the
  mirror, calculated from the two surfaces of the layer. Rays traced both ways agree.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
