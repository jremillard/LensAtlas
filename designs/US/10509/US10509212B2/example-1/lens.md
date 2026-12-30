# Projection lens with an image inside, 14 elements, 3.6 mm, f/1.8

- lens: US10509212B2/example-1
- source: US10509212B2
- example: Example 1, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 1.8
- half_field_deg: 71.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 14 elements with 4 aspheric surfaces. The
focal length is 3.6 mm at f/1.8, with a half field of 71.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 8.1 behind surface 10, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.2641 | 5.3322 | 1.53158 / 55.08 | asphere |
| 2 | -13.8257 | 4.0185 | air | asphere |
| 3 | 71.2012 | 2.0601 | 1.755 / 52.32 |  |
| 4 | 15.4106 | 17.6055 | air |  |
| 5 | -33.2885 | 5.7369 | 1.6485 / 53.03 |  |
| 6 | 33.5835 | 5.4599 | air |  |
| 7 | 52.6156 | 9.3362 | 1.83481 / 42.72 |  |
| 8 | -52.779 | 15.1774 | air |  |
| 9 | 52.6476 | 4.0002 | 1.6779 / 55.34 |  |
| 10 | 357.6832 | 32.208 | air |  |
| 11 | 75.7427 | 17.1941 | 1.59282 / 68.62 |  |
| 12 | -22.3113 | 1.3006 | 1.64769 / 33.84 |  |
| 13 | 30.8865 | 17.9113 | 1.53775 / 74.70 |  |
| 14 | -51.8894 | 4.4 | air |  |
| 15 | -33.1547 | 4.501 | 1.51007 / 56.24 | asphere |
| 16 | -26.5888 | 36.5879 | air | asphere |
| 17 | 106.126 | 7.4338 | 1.84666 / 23.78 |  |
| 18 | 768.383 | 188.755 | air |  |
| 19 | -6161.2774 | 8.9741 | 1.83481 / 42.72 |  |
| 20 | -138.5945 | 132.5308 | air |  |
| 21 | 52.8565 | 0.999 | 1.84666 / 23.78 |  |
| 22 | 26.038 | 7.6795 | 1.59282 / 68.62 |  |
| 23 | -254.7677 | 43.0595 | air |  |
| 24 | 80.6 | 4.4991 | 1.84666 / 23.78 |  |
| 25 | -90.0705 | 9.1 | air |  |
| 26 | infinity | 25 | 1.51633 / 64.14 | plane plate |
| 27 | infinity | 0.3933535 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.4999958 | 2.3946645E-03 | -6.1407254E-05 | -4.0496047E-06 | 2.4989445E-07 | 9.2069235E-10 | -3.3444491E-10 | 3.1346345E-12 | 2.5793211E-13 | -4.1025473E-15 | -1.230471E-16 | 2.4076524E-18 | 3.6897007E-20 | -7.7006545E-22 | -6.7652093E-24 | 1.2979017E-25 | 6.9211982E-28 | -9.0321368E-30 | -3.0219929E-32 |
| 2 | -1.011383152 | 2.6732962E-03 | -1.2925596E-04 | 4.7574879E-05 | -6.1606055E-06 | 3.5967392E-07 | -9.8607657E-09 | 1.1297081E-10 | 3.4415417E-13 | -2.9506928E-13 | 1.9314604E-14 | -1.6059632E-16 | -1.9079382E-17 | 5.018984E-19 | -2.6680865E-23 | 2.2209735E-23 | -7.0718241E-24 | 1.6353785E-25 | -1.1543377E-27 |
| 15 | -2.2568157 | -4.4285021E-04 | 1.9280574E-04 | -1.8911857E-05 | 4.6685926E-07 | 4.8685096E-08 | -2.9292324E-09 | -6.9293615E-11 | 6.777015E-12 | 4.6173769E-14 | -8.6192796E-15 | -5.1069823E-18 | 6.5478391E-18 | -1.044829E-20 | -2.9555063E-21 | 5.5035485E-24 | 7.3094425E-25 | -8.5305775E-28 | -7.6252023E-29 |
| 16 | -0.19634143 | -3.6112675E-04 | 1.5655044E-04 | -8.7512885E-06 | -4.1942113E-07 | 6.966819E-08 | -6.3218583E-10 | -2.2701915E-10 | 5.8263558E-12 | 3.9036316E-13 | -1.3427699E-14 | -3.8656891E-16 | 1.5803085E-17 | 2.2283507E-19 | -1.0363904E-20 | -6.9681336E-23 | 3.604427E-24 | 9.1385801E-27 | -5.1913539E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.0144 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text does not give its place, and it does not say that the display side is telecentric.
  The stop is put where a ray that leaves the display parallel to the axis crosses the axis.
  Projectors with a prism in front of the display are usually built so, and the picture is sharp
  with it.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
