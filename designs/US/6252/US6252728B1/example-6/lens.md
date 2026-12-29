# Head-mounted display optics, one free-form mirror and a prism with 5 faces

- lens: US6252728B1/example-6
- source: US6252728B1
- example: example 6, in text.md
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
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 73.64 | air | pupil of the eye, stop |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | mirror | surface 3 in the patent |
| 4 | coordinate break |  | -43.64284381 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | 1.4924 / 57.6 | surface 6 in the patent |
| 7 | coordinate break |  | -7.62707839 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 10 | coordinate break |  | 9.37204474 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | mirror | surface 8 in the patent |
| 13 | coordinate break |  | -14.29041191 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0 | mirror | surface 9 in the patent |
| 16 | coordinate break |  | -3.3681593 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 0 | air | surface 10 in the patent |
| 19 | coordinate break |  | -1.02678297 |  |  |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 9 | surface 12 | surface 15 | surface 18 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -5.5256E-03 | -2.1875E-02 | 2.8893E-03 | -6.775E-03 | -4.6263E-03 | -3.729E-02 |
| x^0 y^2 | -6.3684E-03 | -3.1321E-02 | 4.1114E-03 | -4.684E-03 | -1.5036E-02 | -4.7066E-02 |
| x^3 y^0 | -5.0823E-06 | 3.8776E-04 | 9.1419E-05 | 1.0729E-04 | -1.7706E-04 | -1.8481E-03 |
| x^1 y^2 | -1.1763E-05 | -3.7323E-04 | -5.3365E-05 | -1.1164E-05 | -1.5742E-04 | -7.072E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | -24.44 | 0 | decenter first |
| 4 | 0 | 0 | 0 | 24.44 | 0 | tilts first |
| 5 | 50.00442719 | 0 | 0 | -48.89 | 0 | decenter first |
| 7 | -50.00442719 | 0 | 0 | 48.89 | 0 | tilts first |
| 8 | 58.7444315 | 0 | 0 | -25.28 | 0 | decenter first |
| 10 | -58.7444315 | 0 | 0 | 25.28 | 0 | tilts first |
| 11 | 58.46861011 | 0 | 0 | 18.32 | 0 | decenter first |
| 13 | -58.46861011 | 0 | 0 | -18.32 | 0 | tilts first |
| 14 | 47.17913149 | 0 | 0 | -99.87 | 0 | decenter first |
| 16 | -47.17913149 | 0 | 0 | 99.87 | 0 | tilts first |
| 17 | 52.57487082 | 0 | 0 | -235.92 | 0 | decenter first |
| 19 | -52.57487082 | 0 | 0 | 235.92 | 0 | tilts first |
| 20 | 54.29117986 | 0 | 0 | -239.11 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x | half width of the picture, half the distance between the x of the two chief rays | fields (12.5, 0) and (-12.5, 0) deg | 4.775 | mm | 0.08 | printed | image display device 9.55 x 7.16 mm in text.md |
| y | half height of the picture, y of the chief ray, magnitude | field (0, 9.44) deg | 3.58 | mm | 0.06 | printed | image display device 9.55 x 7.16 mm in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spots are 0.003 mm rms in the middle and 0.007 mm or less at the edges, for the full 4 mm
  pupil. This tests the whole table.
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
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
