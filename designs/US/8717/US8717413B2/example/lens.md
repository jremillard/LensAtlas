# Camera of a capsule to swallow, folded, with three superconic surfaces

- lens: US8717413B2/example
- source: US8717413B2
- example: tables 1 and 2
- type: endoscope camera, wide-angle
- elements: 7
- surfaces: sphere, conic, superconic, toroid, mirror, tilted
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny camera by Capso Vision for a pill that the patient swallows, from the patent "Imaging system
having a folded optical axis". Four such cameras look out sideways through the round wall of the
capsule and see all of the gut around it. A prism folds the light down to one shared sensor. The
three superconic surfaces are written with powers of the distance from the center of the surface,
not from the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After the mirror the light runs the other way, so thicknesses are negative. The material after the
  mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- Conic: z = c r² / (1 + sqrt(1 - (1+K) c² r²)).
- Superconic: z solves A z² - 2 B z + C = 0, with s² = x² + y² + z², A = k/R, B = 1 + U1 s² + U2 s⁴
  and C = s²/R + V1 s⁴ + V2 s⁶. R is the radius. z stands on both sides, so z has to be found step
  by step: z = C / (B + sqrt(B² - A C)). With all U and V 0 this is a conic with K = k.
- Toroid: the radius cell gives the radius in the y direction and in the x direction.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at a distance of 0.46 from surface 1.
- Stop: surface 10, diameter 0.2.
- Fields, object height in mm as (x, y): (0, 0).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 5.65000, x: infinity | 0.35000 | 1.5855 / 29.91 | window |
| 2 | toroid | y: 5.30000, x: infinity | 1.65000 | air |  |
| 3 | sphere | 4.23651 | 0.40000 | 1.5253 / 55.95 | lens 1 |
| 4 | conic | 0.85058 | 0.76600 | air |  |
| 5 | conic | -1.34677 | 0.58400 | 1.5253 / 55.95 | prism |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 0 | mirror | fold mirror |
| 8 | coordinate break |  | -1.129 |  |  |
| 9 | sphere | infinity | 0 | air | prism, last face |
| 10 | sphere | infinity | -0.10000 | air | stop |
| 11 | conic | -1.30465 | -0.83088 | 1.5253 / 55.95 | lens 2 |
| 12 | conic | 0.78133 | -0.09347 | air |  |
| 13 | conic | 1.18500 | -0.92685 | 1.5855 / 29.91 | lens 3 |
| 14 | superconic | -1.92753 | -0.10000 | air |  |
| 15 | superconic | -1.19992 | -1.63563 | 1.5253 / 55.95 | lens 4 |
| 16 | superconic | 0.86464 | -0.50000 | air |  |
| 17 | sphere | infinity | -0.40500 | 1.5168 / 64.17 | cover glass, surface 18 in the patent |
| 18 | sphere | infinity |  |  | image, surface 19 in the patent |

Materials are index / Abbe number.

| superconic | surface 14 | surface 15 | surface 16 |
|---|---|---|---|
| k | -15.00 | -9.04 | -2.92 |
| U1 | 1.7661 | -1.431 | 0.9462 |
| V1 | -.8681 | 0.5129 | 1.2851 |
| U2 | -.4330 | 0 | 0.4712 |
| V2 | 0.9628 | 0 | -.0185 |

| surface | K |
|---|---|
| 4 | 0.35 |
| 5 | -1.45 |
| 11 | -4.19 |
| 12 | -1.15 |
| 13 | 0.92 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 6 | 0 | 0 | 0 | 45 | 0 | decenter first |
| 8 | 0 | 0 | 0 | 45 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | focal length of the whole lens divided by the focal length of the first lens | close to the axis, without the window | -0.309 |  | 0.001 | printed | text after table 2 |
| conjugate | size of the object divided by the size of its picture | close to the axis | 5.47 |  | 0.1 | printed | text after table 2, "conjugate ratio" |

## Printed but not compared

- Field of view more than 160 degrees in one direction and more than 80 in the other.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. With the light path laid out straight, it meets in points of about 0.004 mm for all angles
  up to 60 degrees, for objects 3 to 10 mm in front of the first lens.
- Two numbers are missing in the patent. The first is the way from the fold mirror to the last face
  of the prism: the table jumps from surface 7 to 9. 1.129 mm is used here. With it the focal length
  of the whole lens is -0.309 times that of the first lens, as the patent says. The second is the
  distance of the object. 0.46 mm in front of the window is used, so that the object is 5.47 times
  as large as its picture. The patent calls 5.47 the "conjugate ratio".
- So the two printed ratios are no independent test here. The sharp picture is.
- The window is called "toroidal", with one radius only. It is the wall of a round capsule, so the
  other radius is taken as infinity. The window curves in the y direction, and the light is folded
  towards x, along the capsule. The direction of the fold is not printed.
- The text says "s² = x² + y² z²", and "kz² - 2R + x² + y² + z² = 0" for the cone. A plus sign and a
  z are missing: s² = x² + y² + z², and k z² - 2 R z + x² + y² + z² = 0. With them the equation
  gives the usual conic when all U and V are 0.
- The size of the stop is not printed. 0.2 mm is used here.
- The Abbe number of the first lens is printed 55.95s.
- The cover glass: the patent names surface 18 "cover glass" and gives its thickness as the last
  distance before the image.
