# Projection lens with an image inside, 14 elements, 3.6 mm, f/1.79

- lens: US10509212B2/example-2
- source: US10509212B2
- example: Example 2, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 1.79
- half_field_deg: 71.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 14 elements with 4 aspheric surfaces. The
focal length is 3.6 mm at f/1.79, with a half field of 71.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 7.82 behind surface 22, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.1505 | 4.7817 | 1.53158 / 55.08 | asphere |
| 2 | -13.9188 | 4.138 | air | asphere |
| 3 | 72.1695 | 2.0971 | 1.7725 / 49.62 |  |
| 4 | 15.9346 | 19.5487 | air |  |
| 5 | -30.838 | 5.8715 | 1.6516 / 58.55 |  |
| 6 | 39.9915 | 5.0658 | air |  |
| 7 | 60.3438 | 8.9883 | 1.83481 / 42.72 |  |
| 8 | -49.5325 | 27.4817 | air |  |
| 9 | 44.4406 | 4.536 | 1.59282 / 68.62 |  |
| 10 | 399.0062 | 30.6915 | air |  |
| 11 | 66.9803 | 17.0323 | 1.59282 / 68.62 |  |
| 12 | -23.6227 | 1.2993 | 1.68893 / 31.16 |  |
| 13 | 29.3078 | 19.3647 | 1.53775 / 74.70 |  |
| 14 | -60.736 | 4.773 | air |  |
| 15 | -27.1126 | 4.5086 | 1.51007 / 56.24 | asphere |
| 16 | -22.35 | 35.073 | air | asphere |
| 17 | 109.904 | 10.2106 | 1.84666 / 23.78 |  |
| 18 | 5752.5002 | 199.9987 | air |  |
| 19 | -1630.0189 | 8.5 | 1.83481 / 42.72 |  |
| 20 | -134.4849 | 125.5516 | air |  |
| 21 | 57.4098 | 1.0008 | 1.84666 / 23.78 |  |
| 22 | 27.9999 | 8.8357 | 1.59282 / 68.62 |  |
| 23 | -252.3368 | 49.8739 | air |  |
| 24 | 97.8544 | 4.501 | 1.92286 / 20.88 |  |
| 25 | -91.1934 | 9.1 | air |  |
| 26 | infinity | 25 | 1.51633 / 64.14 | plane plate |
| 27 | infinity | 0.3871391 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.94077123 | 3.1764698E-03 | -9.3811949E-05 | -4.8655612E-06 | 3.3962205E-07 | 1.6300228E-10 | -4.4203958E-10 | 5.6477053E-12 | 3.2291467E-13 | -6.7017425E-15 | -1.3722357E-16 | 3.8282854E-18 | 3.1929131E-20 | -1.2083622E-21 | -2.9387204E-24 | 2.0195645E-25 | -1.9203799E-28 | -1.3970253E-29 | 4.2833716E-32 |
| 2 | -0.993083263 | 2.7615604E-03 | -1.4936463E-04 | 4.8167827E-05 | -6.2004895E-06 | 3.7671793E-07 | -1.0923612E-08 | 1.0126872E-10 | 2.1726518E-12 | -2.7328367E-13 | 1.7391016E-14 | -2.2228934E-16 | -1.709584E-17 | 5.7994196E-19 | -2.2350932E-21 | 8.0274762E-24 | -6.9337704E-24 | 1.8258601E-25 | -1.3991719E-27 |
| 15 | 0.2132893 | -2.0438065E-04 | 1.6513885E-04 | -1.2284473E-05 | 1.8666289E-07 | 2.7667061E-08 | -1.1498411E-09 | -4.5807173E-11 | 2.4625422E-12 | 4.8364254E-14 | -2.8288733E-15 | -3.1717436E-17 | 1.9199068E-18 | 1.2580213E-20 | -7.6931005E-22 | -2.7622761E-24 | 1.6821341E-25 | 2.5730754E-28 | -1.5468652E-29 |
| 16 | -0.30492494 | -3.5222927E-04 | 1.7010431E-04 | -8.7916919E-06 | -2.7480452E-07 | 5.1857719E-08 | -8.4509156E-10 | -1.3349034E-10 | 4.3708682E-12 | 1.8046184E-13 | -7.87423E-15 | -1.3676194E-16 | 7.5360612E-18 | 5.8120607E-20 | -4.0715705E-21 | -1.2767124E-23 | 1.1733705E-24 | 1.0981766E-27 | -1.404715E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.0144 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced at full aperture, the image is sharpest about 0.1 mm in front of the paraxial focus, over
  the whole field.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text does not give its place, and it does not say that the display side is telecentric.
  The stop is put where a ray that leaves the display parallel to the axis crosses the axis.
  Projectors with a prism in front of the display are usually built so, and the picture is sharp
  with it.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
