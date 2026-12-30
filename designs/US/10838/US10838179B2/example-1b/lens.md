# Projection lens with an intermediate image, 7.46 mm, f/2.5, 135 degrees

- lens: US10838179B2/example-1b
- source: US10838179B2
- example: Example 1b in text.md
- type: projection lens
- elements: 18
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

Very wide projection lens for a projector that stands close to the screen. By FUJIFILM Corporation,
from the patent "Wide-angle lens, projection lens, relay lens, projection-type display apparatus,
and relay lens unit". The rear part is a relay lens that images the small display into the lens; the
front part projects this intermediate image onto the screen. The front part is the same in examples
1a to 1c, with three relay parts that can be exchanged. Real light goes from the display to the
screen, against the order of the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.5 degrees.
- Image plane: the paraxial focus, at the last surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.3204 | 5 | 1.53158 / 55.08 | element 1, asphere |
| 2 | -1417.051 | 15.41 | air | asphere |
| 3 | 82.4188 | 3.275 | 1.58913 / 61.13 | element 2 |
| 4 | 30.7666 | 5.3165 | air |  |
| 5 | 45.6383 | 2.1543 | 1.8919 / 37.13 | element 3 |
| 6 | 24.2352 | 6.8248 | air |  |
| 7 | 64.4999 | 1.7533 | 1.71299 / 53.87 | element 4 |
| 8 | 18.3631 | 8.9822 | air |  |
| 9 | 30.4215 | 3.7176 | 1.58573 / 59.7 | element 5, asphere |
| 10 | 28.3248 | 21.8359 | air | asphere |
| 11 | 49.0386 | 13.9993 | 1.804 / 46.58 | element 6 |
| 12 | -32.0595 | 2 | 1.80518 / 25.46 | element 7 |
| 13 | -80.4358 | 17.4526 | air |  |
| 14 | 48.289 | 13.4356 | 1.497 / 81.54 | element 8 |
| 15 | -23.3246 | 1.6557 | 1.84666 / 23.78 | element 9 |
| 16 | -54.0229 | 21.3983 | air |  |
| 17 | -40.1407 | 4.4589 | 1.6935 / 53.18 | element 10, asphere |
| 18 | -22.955 | 65.3564 | air | the intermediate image lies behind this surface, asphere |
| 19 | -156.0746 | 13.2953 | 1.7725 / 49.6 | element 11 |
| 20 | -62.688 | 122.5587 | air |  |
| 21 | 163.0959 | 7.4701 | 1.85026 / 32.27 | element 12 |
| 22 | -352.6655 | 69.9998 | air |  |
| 23 | 25.9154 | 10.2271 | 1.497 / 81.54 | element 13 |
| 24 | -215.5107 | 4.0091 | 1.51742 / 52.43 | element 14 |
| 25 | 19.8552 | 4.6902 | air |  |
| 26 | infinity | 9.7247 | air | stop |
| 27 | -26.8569 | 1.2006 | 1.85478 / 24.8 | element 15 |
| 28 | 96.6154 | 0.2449 | air |  |
| 29 | 142.0026 | 4.2556 | 1.497 / 81.54 | element 16 |
| 30 | -34.4511 | 0.1996 | air |  |
| 31 | 92.4923 | 5.0758 | 1.497 / 81.54 | element 17 |
| 32 | -35.2584 | 42.2219 | air |  |
| 33 | 92.7669 | 7.9994 | 1.89286 / 20.36 | element 18 |
| 34 | -223.02 | 31.0168 | air |  |
| 35 | infinity | 29 | 1.51633 / 64.14 | prism and cover glass |
| 36 | infinity | -0.0363 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.2303863707 | 5.934865177E-04 | -5.5214830356E-06 | -4.7810130831E-07 | 1.7266351409E-08 | -2.1944092816E-11 | -8.9217997578E-12 | 1.1835040062E-13 | 1.9812484654E-15 | -5.0437871041E-17 | -7.2259851204E-20 | 8.9232672372E-21 | -3.7905184864E-23 | -5.948105918E-25 | 4.344076484E-27 |
| 2 | -16.000001669 | 8.9304848786E-04 | -1.0631852523E-04 | 1.6534353217E-05 | -1.9436051391E-06 | 1.5601936768E-07 | -8.8082963749E-09 | 3.60018113E-10 | -1.0802949795E-11 | 2.3804482681E-13 | -3.8040779225E-15 | 4.2866646933E-17 | -3.2283777031E-19 | 1.458367628E-21 | -2.9891167401E-24 |
| 9 | 0 | 0 | -4.8932689363E-05 | 0 | 1.1659600714E-08 | 0 | 2.4584736304E-10 | 0 | -3.2048099681E-13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | -4.2703972942E-05 | 0 | 7.6369345203E-09 | 0 | 3.390994365E-10 | 0 | -7.6316904201E-13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | -16.000006838 | -2.6044996332E-04 | 8.4021209852E-05 | -1.0673878463E-05 | 3.8911814665E-07 | 4.3612584932E-08 | -5.68521824E-09 | 1.5814794803E-10 | 1.4949203793E-11 | -1.2466380258E-12 | 4.8429489777E-15 | 2.4463805447E-15 | -5.8765544839E-17 | -1.5683277766E-18 | 5.4529421685E-20 |
| 18 | -4.0092100119 | -3.0355906384E-04 | 9.449900779E-05 | -1.0477322645E-05 | 4.5619610724E-07 | 2.8491540227E-08 | -5.032033308E-09 | 2.3054675416E-10 | 7.7515084926E-12 | -1.1637237572E-12 | 1.94818357E-14 | 1.8097312178E-15 | -6.3286247217E-17 | -6.6718610062E-19 | 3.6577415411E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | printed without sign | -7.46 | mm | 0.01 | printed | Example 1b in text.md |
| Bf | distance from the last lens to the image, with the prism counted as air of the same optical length | object at infinity | 50.11 | mm | 0.05 | printed | Example 1b in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The air-equivalent distance from the last lens to the image is printed as Bf = 50.11 and follows
  (50.11). The image lies directly behind the last surface.
- Beams at 0, 30, 50 degrees with 80 percent of the aperture meet within 0.004 mm (rms). The picture
  has nearly no distortion: at 50 degrees the image height is 8.93, f tan w = 8.89.
- The odd terms of the aspheric surfaces use the distance from the axis, not the height with its
  sign. The patent prints KA = 1 + K.
- The table was read by an AI from the text of the patent and traced before it was taken.
