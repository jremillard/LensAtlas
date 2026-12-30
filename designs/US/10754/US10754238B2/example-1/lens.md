# Projection lens with an image inside, 17 elements, 7.46 mm, f/2.5

- lens: US10754238B2/example-1
- source: US10754238B2
- example: Example 1, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.46
- f_number: 2.5
- half_field_deg: 67.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 17 elements with 6 aspheric surfaces. The
focal length is 7.46 mm at f/2.5, with a half field of 67.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 12.8 behind surface 26, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.3204 | 5 | 1.53158 / 55.08 | asphere |
| 2 | -1417.051 | 15.41 | air | asphere |
| 3 | 82.4188 | 3.275 | 1.58913 / 61.13 |  |
| 4 | 30.7666 | 5.3165 | air |  |
| 5 | 45.6383 | 2.1543 | 1.8919 / 37.13 |  |
| 6 | 24.2352 | 6.8248 | air |  |
| 7 | 64.4999 | 1.7533 | 1.71299 / 53.87 |  |
| 8 | 18.3631 | 8.9822 | air |  |
| 9 | 30.4215 | 3.7176 | 1.58573 / 59.70 | asphere |
| 10 | 28.3248 | 21.8359 | air | asphere |
| 11 | 49.0386 | 13.9993 | 1.804 / 46.58 |  |
| 12 | -32.0595 | 2 | 1.80518 / 25.46 |  |
| 13 | -80.4358 | 17.4526 | air |  |
| 14 | 48.289 | 13.4356 | 1.497 / 81.54 |  |
| 15 | -23.3246 | 1.6557 | 1.84666 / 23.78 |  |
| 16 | -54.0229 | 21.3983 | air |  |
| 17 | -40.1407 | 4.4589 | 1.6935 / 53.18 | asphere |
| 18 | -22.955 | 65.8589 | air | asphere |
| 19 | -145.5518 | 10.7319 | 1.7725 / 49.60 |  |
| 20 | -62.3071 | 55 | air |  |
| 21 | infinity | 54.1401 | air |  |
| 22 | 318.5191 | 9.2901 | 1.64769 / 33.79 |  |
| 23 | -181.9989 | 61.7771 | air |  |
| 24 | infinity | 40 | air |  |
| 25 | 27.4511 | 2.8745 | 1.53172 / 48.84 |  |
| 26 | 33.1955 | 16.8747 | air |  |
| 27 | infinity | 23.7186 | air |  |
| 28 | -27.7688 | 4.7775 | 1.85478 / 24.80 |  |
| 29 | 89.9979 | 0.1894 | air |  |
| 30 | 98.9499 | 7.8157 | 1.497 / 81.54 |  |
| 31 | -37.0085 | 0.5627 | air |  |
| 32 | 127.2844 | 9.0281 | 1.497 / 81.54 |  |
| 33 | -63.6949 | 31.2965 | air |  |
| 34 | 147.0807 | 7.3952 | 1.89286 / 20.36 |  |
| 35 | -193.5461 | 23.0227 | air |  |
| 36 | infinity | 88 | 1.51633 / 64.14 | plane plate |
| 37 | infinity | -0.03698809 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.230386371 | 5.934865177E-04 | -5.5214830356E-06 | -4.7810130831E-07 | 1.7266351409E-08 | -2.1944092816E-11 | -8.9217997578E-12 | 1.1835040062E-13 | 1.9812484654E-15 | -5.0437871041E-17 | -7.2259851204E-20 | 8.9232672372E-21 | -3.7905184864E-23 | -5.948105918E-25 | 4.344076484E-27 |
| 2 | -16.000001669 | 8.9304848786E-04 | -1.0631852523E-04 | 1.6534353217E-05 | -1.9436051391E-06 | 1.5601936768E-07 | -8.8082963749E-09 | 3.60018113E-10 | -1.0802949795E-11 | 2.3804482681E-13 | -3.8040779225E-15 | 4.2866646933E-17 | -3.2283777031E-19 | 1.458367628E-21 | -2.9891167401E-24 |
| 9 | 0 | 0 | -4.8932689363E-05 | 0 | 1.1659600714E-08 | 0 | 2.4584736304E-10 | 0 | -3.2048099681E-13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | -4.2703972942E-05 | 0 | 7.6369345203E-09 | 0 | 3.390994365E-10 | 0 | -7.6316904201E-13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | -16.000006838 | -2.6044996332E-04 | 8.4021209852E-05 | -1.0673878463E-05 | 3.8911814665E-07 | 4.3612584932E-08 | -5.68521824E-09 | 1.5814794803E-10 | 1.4949203793E-11 | -1.2466380258E-12 | 4.8429489777E-15 | 2.4463805447E-15 | -5.8765544839E-17 | -1.5683277766E-18 | 5.4529421685E-20 |
| 18 | -4.009210012 | -3.0355906384E-04 | 9.449900779E-05 | -1.0477322645E-05 | 4.5619610724E-07 | 2.8491540227E-08 | -5.032033308E-09 | 2.3054675416E-10 | 7.7515084926E-12 | -1.1637237572E-12 | 1.94818357E-14 | 1.8097312178E-15 | -6.3286247217E-17 | -6.6718610062E-19 | 3.6577415411E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.46 | mm | 0.0298 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent places two flat mirrors in the light path to fold it. They are left out here; the path
  is drawn straight, with the same distances.
- Stop: the text says that the display side is telecentric. The stop is put where a ray that is
  parallel to the axis there crosses the axis.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
