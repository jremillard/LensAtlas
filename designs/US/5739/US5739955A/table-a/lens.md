# Optics of a head-mounted display for both eyes, 45 degrees

- lens: US5739955A/table-a
- source: US5739955A
- example: Table A, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 22.6
- wavelength_um: 0.5876
- reading: AI

## Description

The optics of a virtual reality headset, by Virtuality. Both eyes look at one small display above
the nose. For each eye there is a curved mirror, a half-silvered plate that splits the light between
the eyes, a flat folding mirror and a pair of plastic lenses. The table runs backward, from the eye
to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The path of the light is unfolded: the flat mirror S6 and the reflection at the beam splitter S7
  are left out, and the plate of the beam splitter stands upright.

## System

- Object at infinity.
- Stop: surface 1, the pupil of the eye.
- Entrance pupil diameter 20.
- Half field: 22.6 degrees.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 30 | air | pupil of the eye, S1 in the patent |
| 2 | sphere | 73.399 | 10 | 1.490082 | S2 |
| 3 | even asphere | -33.651 | 1 | air | S3 |
| 4 | even asphere | 33.651 | 10 | 1.490082 | S4 |
| 5 | sphere | -73.399 | 72 | air | S5; the folding mirror S6 stands 40 mm behind it |
| 6 | sphere | infinity | 30 | air | beam splitter S7, light is reflected |
| 7 | sphere | -70.722 | -30 | mirror | S8 |
| 8 | sphere | infinity | -1.5 | 1.522489 | beam splitter S9, light goes through |
| 9 | sphere | infinity | -30.05 | air | S10 |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 4.901794E-06 | 3.678384E-09 |
| 4 | 0 | -4.901794E-06 | -3.678384E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface | light from infinity | -29.6 | mm | 0.6 | printed | places of S7, S8 and S11 in Table A, text.md |
| image_height | height on the display of the ray through the middle of the pupil | 22.6 degrees | 7.5 | mm | 0.1 | printed | half the width of S11 in Table A, half the field in Table C, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent gives the places of all surfaces in one coordinate system. The distances
  here are taken from it: 40 mm from S5 to the folding mirror, 32 mm to the beam splitter, 30 mm to
  the curved mirror. The display is 31.1 mm from the middle of the beam splitter.
- The patent prints the radii without signs, except that of the mirror. Both lenses must be
  biconvex, with the stronger faces towards each other: only then the light comes together near
  the display. The signs of the aspheric
  terms are chosen in the same way: they flatten both strong faces and make the picture sharper.
- The beam splitter plate stands at 45 degrees in reality; that shifts the light a little and adds a
  small error that is not shown here. The printed places put the display 61.1 mm in front of the
  mirror along the axis, 29.6 mm behind the plate as it stands here. The light from infinity comes
  together at 30.05 mm, and this distance is used.
- The text writes the second aspheric term with the fifth power of the height and calls it a6. With
  the sixth power the picture is sharp and flat: 7 to 12 micrometers (rms) with a pupil of 8 mm up
  to 22.6 degrees, and the edge of the field falls 7.48 mm from the middle, half the printed width
  of 15 mm. With the fifth power it is not.
- The printed field is 45.2 by 33.5 degrees; the display is 15 by 11 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
