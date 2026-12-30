# Zoom lens, 9 elements, 5.97 to 16.88 mm, f/2.78 to 4.47

- lens: US6804064B2/embodiment-2
- source: US6804064B2
- example: Embodiment of Numeric Value 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.88
- f_number: 2.78 to 4.47
- half_field_deg: 39.13 to 15.48
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and portable information
terminal apparatus". It has 9 elements and 6 aspheric surfaces. The focal length is 5.97 to 16.88 mm
at f/2.78 to 4.47, with a half field of 39.13 to 15.48 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.78 | 39.13 | 21.111 | 1.926 | 3.29 | 1.044933 |
| 2 | 10.05 | not given | not given | 8.942 | 6.892 | 3.1 | 0.9479885 |
| 3 | 16.88 | 4.47 | 15.48 | 1.606 | 14.611 | 3.1 | 0.9409056 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.775 | 1.21 | 1.8042 / 46.5 | element 1 |
| 2 | 7.448 | 3.77 | air |  |
| 3 | 56.813 | 1.41 | 1.53048 / 55.78 | element 2, asphere |
| 4 | 8.551 | 3.06 | air | asphere |
| 5 | 17.779 | 1.88 | 1.84666 / 23.78 | element 3 |
| 6 | 50.274 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 7.718 | 1.75 | 1.7433 / 49.33 | element 4, asphere |
| 9 | 18.026 | 1 | air |  |
| 10 | 13.857 | 3.39 | 1.80518 / 25.46 | element 5 |
| 11 | 4.65 | 3.76 | 1.48749 / 70.44 | element 6 |
| 12 | 24.198 | 0.5 | air |  |
| 13 | 14.578 | 3 | 1.53048 / 55.78 | element 7, asphere |
| 14 | 122.346 | d14 | air | asphere |
| 15 | 10.918 | 1.58 | 1.53048 / 55.8 | element 8, asphere |
| 16 | 16.371 | d16 | air |  |
| 17 | infinity | 3.33 | 1.5168 / 64.2 | element 9 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -2.10448E-04 | 5.04148E-06 | -2.42816E-08 | -6.56401E-11 | 0 | 0 | 0 | 0 |
| 4 | 0 | -5.491E-04 | -1.35386E-06 | 4.53082E-07 | -2.60541E-08 | 5.8768E-10 | -1.13968E-12 | -1.92632E-13 | 2.36265E-15 |
| 8 | 0 | -8.89606E-05 | -1.65729E-06 | -4.6209079E-08 | 2.47332E-09 | 0 | 0 | 0 | 0 |
| 13 | 0 | -4.87327E-04 | -1.41052E-05 | 5.40166E-07 | 3.75653E-09 | 0 | 0 | 0 | 0 |
| 14 | 0 | -1.61674E-04 | -8.59375E-06 | -7.3302E-07 | 2.44131E-08 | 0 | 0 | 0 | 0 |
| 15 | 0 | -7.85817E-05 | 1.08028E-06 | -6.5502E-08 | 1.31296E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Embodiment of Numeric Value 2 in text.md |
| f_2 | focal length | position 2 | 10.05 | mm | 0.0402 | printed | Embodiment of Numeric Value 2 in text.md |
| f_3 | focal length | position 3 | 16.88 | mm | 0.0675 | printed | Embodiment of Numeric Value 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the glass of the third positive lens (surface 13) is printed as 1.58910 /
  61.30. The text calls it a plastic lens. With 1.53048 / 55.78, the plastic of the other
  embodiments, the printed focal lengths follow within 0.1 % and the printed ratio f2/f2p = 0.464
  comes out; as printed they are 4 to 6 % off and the ratio is 0.504.
- Lost minus sign: A8 of surface 8 is printed as 4.62E-08. With the minus sign the light focuses at
  full aperture at all positions; as printed it misses the focus by 1 mm at the long end.
- Away from the axis the picture is less sharp than in the third embodiment. `A8` of surface 14
  (printed as -0.733020e-6) is probably too large by a power of ten or more, but which one can't be
  told, so it was left as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
