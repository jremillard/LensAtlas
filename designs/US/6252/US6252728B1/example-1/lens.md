# Head-mounted display optics, one free-form mirror and a prism with 4 faces

- lens: US6252728B1/example-1
- source: US6252728B1
- example: example 1, in text.md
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
| 1 | sphere | infinity | 67.55 | air | pupil of the eye, stop |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | mirror | surface 3 in the patent |
| 4 | coordinate break |  | -37.55433864 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | 1.4924 / 57.6 | surface 6 in the patent |
| 7 | coordinate break |  | -10.79195439 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 10 | coordinate break |  | 2.04283143 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | mirror | surface 8 in the patent |
| 13 | coordinate break |  | 8.46793103 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0 | air | surface 9 in the patent |
| 16 | coordinate break |  | 1.4265009 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 9 | surface 12 | surface 15 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -6.4809E-03 | -1.3203E-02 | 1.1542E-02 | 4.6069E-03 | 5.2451E-02 |
| x^0 y^2 | -6.5389E-03 | -5.4254E-02 | 6.7556E-04 | -1.5303E-02 | 5.1792E-02 |
| x^3 y^0 | -1.3562E-05 | 3.0362E-04 | -1.4651E-05 | 2.9034E-04 | 3.904E-03 |
| x^1 y^2 | -1.8827E-05 | -9.0856E-04 | -2.4138E-04 | -2.8459E-05 | -1.4161E-03 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | -26.55 | 0 | decenter first |
| 4 | 0 | 0 | 0 | 26.55 | 0 | tilts first |
| 5 | 50.00423599 | 0 | 0 | -52.24 | 0 | decenter first |
| 7 | -50.00423599 | 0 | 0 | 52.24 | 0 | tilts first |
| 8 | 64.22268599 | 0 | 0 | -67.65 | 0 | decenter first |
| 10 | -64.22268599 | 0 | 0 | 67.65 | 0 | tilts first |
| 11 | 48.74811201 | 0 | 0 | -108.41 | 0 | decenter first |
| 13 | -48.74811201 | 0 | 0 | 108.41 | 0 | tilts first |
| 14 | 57.422041 | 0 | 0 | -131.93 | 0 | decenter first |
| 16 | -57.422041 | 0 | 0 | 131.93 | 0 | tilts first |
| 17 | 58.82385953 | 0 | 0 | -135.5 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x | half width of the picture, half the distance between the x of the two chief rays | fields (12.5, 0) and (-12.5, 0) deg | 4.775 | mm | 0.08 | printed | image display device 9.55 x 7.16 mm in text.md |
| y | half height of the picture, y of the chief ray, magnitude | field (0, 9.44) deg | 3.58 | mm | 0.06 | printed | image display device 9.55 x 7.16 mm in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spots are 0.004 mm rms in the middle and 0.024 mm or less at the edges, for the full 4 mm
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
