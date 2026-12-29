# Head-mounted display optics, one free-form mirror and a prism with 3 faces, one used twice

- lens: US6252728B1/example-3
- source: US6252728B1
- example: example 3, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: AI

## Description

The optics of a head-mounted display, by Olympus. A small display is imaged by a plastic prism to a
real picture in the air in front of a concave mirror, and the mirror shows it to the eye. The mirror
and all faces of the prism are free-form surfaces. The table runs from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way. The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y, a positive tilt about y turns it towards +x. Its thickness
  follows the new z axis.

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (12.5, 0), (-12.5, 0), (0, 9.44).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 70 | air | pupil of the eye, stop |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | mirror | surface 3 in the patent |
| 4 | coordinate break |  | -30.36266842 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | 1.4924 / 57.6 | surface 6 in the patent |
| 7 | coordinate break |  | -7.42297065 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 10 | coordinate break |  | 1.604555 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | mirror | surface 8 in the patent |
| 13 | coordinate break |  | -1.604555 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0 | air | surface 9 in the patent |
| 16 | coordinate break |  | -7.21723152 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 9 | surface 12 | surface 15 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -9.834E-03 | -9.1091E-02 | -3.0394E-04 | -1.197E-02 | -3.0394E-04 |
| x^0 y^2 | -1.0506E-02 | -8.7855E-02 | 2.6694E-03 | -1.4839E-02 | 2.6694E-03 |
| x^3 y^0 | -2.4469E-05 | -4.7291E-04 | -4.6579E-05 | 6.7739E-05 | -4.6579E-05 |
| x^1 y^2 | -3.3071E-05 | 1.5047E-03 | 1.1331E-03 | 1.2618E-03 | 1.1331E-03 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | -20 | 0 | decenter first |
| 4 | 0 | 0 | 0 | 20 | 0 | tilts first |
| 5 | 25.47783317 | 0 | 0 | -40 | 0 | decenter first |
| 7 | -25.47783317 | 0 | 0 | 40 | 0 | tilts first |
| 8 | 31.7064451 | 0 | 0 | 18.06 | 0 | decenter first |
| 10 | -31.7064451 | 0 | 0 | -18.06 | 0 | tilts first |
| 11 | 38.19250734 | 0 | 0 | 48.08 | 0 | decenter first |
| 13 | -38.19250734 | 0 | 0 | -48.08 | 0 | tilts first |
| 14 | 31.7064451 | 0 | 0 | 18.06 | 0 | decenter first |
| 16 | -31.7064451 | 0 | 0 | -18.06 | 0 | tilts first |
| 17 | 34.89728173 | 0 | 0 | 20.79 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x | half width of the picture, half the distance between the x of the two chief rays | fields (12.5, 0) and (-12.5, 0) deg | 4.775 | mm | 0.15480582 | printed | image display device 9.55 x 7.16 mm in text.md |
| y | half height of the picture, y of the chief ray, magnitude | field (0, 9.44) deg | 3.58 | mm | 0.18206857 | printed | image display device 9.55 x 7.16 mm in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficient of y^2 of surface 6 is printed with the name C_5, which would be xy. It is read as
  C_6 like in all other surfaces.
- The spots are 0.009 mm rms in the middle and 0.061 mm or less at the edges, for the full 4 mm
  pupil. This tests the whole table.
- The picture is not as straight as in Examples 1, 5, 6 and 7: the chief rays of the fields (12.5,
  0), (-12.5, 0) and (0, 9.44) land at x = -4.76, x = 4.52 and (x, y) = (0.24, -3.42). The three
  examples with a mirror tilt of 20 degrees behave the same way, so this is taken for real
  distortion and not for a misprint.
- The table is traced from the eye to the display, as in the patent. The real light goes the other
  way. The object in this direction is the virtual picture that the eye sees, 1000 mm in front of
  it, so its distance from surface 1 is negative here.
- The patent gives the places in two steps: the mirror in the axes of the pupil, and the prism in
  the axes of its first face, which lies on the ray along the axis behind the mirror. Here all
  places are worked out in the axes of the pupil. Each surface stands between two coordinate breaks,
  and the second one undoes the first. A thickness is the step in Z to the next surface and is
  negative where the light turns back.
- A positive tilt beta of the patent turns the z axis towards -x; the sign is reversed here.
- The coefficients C_4, C_6, C_7, C_9 of the patent belong to x^2, y^2, x^3, x y^2.
- The light meets the first face of the prism in the patent (surfaces 7 and 9 in the patent) twice:
  it is reflected there and later leaves through it.
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
