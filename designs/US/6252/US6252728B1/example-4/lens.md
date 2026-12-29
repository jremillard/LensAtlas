# Head-mounted display optics, one free-form mirror and a prism with 4 faces

- lens: US6252728B1/example-4
- source: US6252728B1
- example: example 4, in text.md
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
| 4 | coordinate break |  | -29.35257421 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | 1.4924 / 57.6 | surface 6 in the patent |
| 7 | coordinate break |  | -9.48090003 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 10 | coordinate break |  | 8.61061419 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | mirror | surface 8 in the patent |
| 13 | coordinate break |  | -7.46638203 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0 | air | surface 9 in the patent |
| 16 | coordinate break |  | -1.21225445 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 9 | surface 12 | surface 15 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -8.4472E-03 | -3.1437E-02 | 1.1113E-02 | -8.338E-03 | 4.8025E-02 |
| x^0 y^2 | -9.3935E-03 | -1.0041E-02 | 1.6971E-02 | -6.9282E-03 | 6.7309E-02 |
| x^3 y^0 | -8.8487E-07 | -2.332E-03 | 6.552E-05 | 8.41E-04 | 3.0137E-03 |
| x^1 y^2 | -5.3784E-05 | -1.2347E-03 | -1.2986E-04 | -1.9074E-05 | -3.3813E-03 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | -20 | 0 | decenter first |
| 4 | 0 | 0 | 0 | 20 | 0 | tilts first |
| 5 | 24.62556149 | 0 | 0 | -40.5 | 0 | decenter first |
| 7 | -24.62556149 | 0 | 0 | 40.5 | 0 | tilts first |
| 8 | 32.63319751 | 0 | 0 | -15.02 | 0 | decenter first |
| 10 | -32.63319751 | 0 | 0 | 15.02 | 0 | tilts first |
| 11 | 34.16731723 | 0 | 0 | 31.1 | 0 | decenter first |
| 13 | -34.16731723 | 0 | 0 | -31.1 | 0 | tilts first |
| 14 | 24.58471114 | 0 | 0 | 50.84 | 0 | decenter first |
| 16 | -24.58471114 | 0 | 0 | -50.84 | 0 | tilts first |
| 17 | 22.99397573 | 0 | 0 | 52.69 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x | half width of the picture, half the distance between the x of the two chief rays | fields (12.5, 0) and (-12.5, 0) deg | 4.775 | mm | 0.20277137 | printed | image display device 9.55 x 7.16 mm in text.md |
| y | half height of the picture, y of the chief ray, magnitude | field (0, 9.44) deg | 3.58 | mm | 0.23939117 | printed | image display device 9.55 x 7.16 mm in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- C_4 (x^2) and C_6 (y^2) of surface 6, the first face of the prism, are printed as +3.1437e-2 and
  +1.0041e-2. In the other examples both are negative. With both minus signs the middle of the
  picture is sharp within 0.002 mm rms, with the printed signs it is blurred by 0.2 mm. So the minus
  signs are used.
- The spots are 0.002 mm rms in the middle and 0.031 mm or less at the edges, for the full 4 mm
  pupil. This tests the whole table.
- The picture is not as straight as in Examples 1, 5, 6 and 7: the chief rays of the fields (12.5,
  0), (-12.5, 0) and (0, 9.44) land at x = -5.15, x = 4.05 and (x, y) = (0.57, -3.37). The three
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
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
