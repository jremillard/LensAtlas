# Miniature camera lens, 10 elements, 7.42 mm, f/1.6

- lens: US11927728B2/example-1
- source: US11927728B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 10
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.42
- f_number: 1.6
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens group". It
has 10 elements and 20 aspheric surfaces. The focal length is 7.42 mm at f/1.6, with a half field of
38.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7893 | air | 0 in the patent, stop |
| 2 | 3.3073 | 0.89 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 8.6651 | 0.1588 | air | 2 in the patent, asphere |
| 4 | 14.0619 | 0.32 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 19.1925 | 0.0587 | air | 4 in the patent, asphere |
| 6 | 34.257 | 0.32 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | 7.6835 | 0.164 | air | 6 in the patent, asphere |
| 8 | 4.0486 | 0.9005 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 12.4552 | 0.3943 | air | 8 in the patent, asphere |
| 10 | 8.1143 | 0.32 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 7.2904 | 0.4714 | air | 10 in the patent, asphere |
| 12 | -7.0581 | 0.4085 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -4.6328 | 0.05 | air | 12 in the patent, asphere |
| 14 | -37.1755 | 0.7423 | 1.68 / 19.2 | 13 in the patent, element 7, asphere |
| 15 | -19.6144 | 0.4915 | air | 14 in the patent, asphere |
| 16 | -20.2173 | 0.7187 | 1.67 / 20.4 | 15 in the patent, element 8, asphere |
| 17 | -19.732 | 0.5443 | air | 16 in the patent, asphere |
| 18 | -5.537 | 0.45 | 1.62 / 23.5 | 17 in the patent, element 9, asphere |
| 19 | -7.5792 | 0.2238 | air | 18 in the patent, asphere |
| 20 | -4.3836 | 0.45 | 1.55 / 56.1 | 19 in the patent, element 10, asphere |
| 21 | 19.494 | 0.2337 | air | 20 in the patent, asphere |
| 22 | infinity | 0.21 | 1.52 / 64.2 | 21 in the patent |
| 23 | infinity | 0.3797 | air | 22 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.2871 | -0.00042471 | 0.00045449 | -0.0012059 | 0.00088192 | -0.00040318 | 0.00010934 | -1.7333e-05 | 1.4774e-06 | -5.0788e-08 |
| 3 | -48.6617 | 0.0059249 | -0.0077809 | 0.0072496 | -0.0051913 | 0.002408 | -0.00069002 | 0.00011764 | -1.0931e-05 | 4.294e-07 |
| 4 | -99 | -0.011541 | -0.0004337 | 0.0097675 | -0.0092606 | 0.0047683 | -0.0014823 | 0.0002711 | -2.6633e-05 | 1.0804e-06 |
| 5 | 66.8812 | -0.0060894 | -0.0074822 | 0.018121 | -0.015485 | 0.0078054 | -0.0024484 | 0.00046099 | -4.7188e-05 | 1.9993e-06 |
| 6 | 99 | 0.026297 | -0.032328 | 0.024176 | -0.012666 | 0.0046504 | -0.0010929 | 0.00015256 | -1.1132e-05 | 2.922e-07 |
| 7 | -38.4242 | 0.026386 | -0.034289 | 0.019925 | -0.0065478 | 0.0010202 | 0.00012517 | -8.3182e-05 | 1.2824e-05 | -6.7509e-07 |
| 8 | 0.3684 | -0.0059603 | -0.0080311 | 0.0030048 | 0.0013961 | -0.0017195 | 0.00079976 | -0.0001998 | 2.6217e-05 | -1.4272e-06 |
| 9 | 31.7379 | -0.013281 | -0.0039626 | 0.0034921 | -0.0036325 | 0.0025652 | -0.0010282 | 0.0002363 | -2.8789e-05 | 1.3992e-06 |
| 10 | -18.4569 | -0.021436 | -0.0071154 | 0.0053263 | -0.0059906 | 0.0057056 | -0.002752 | 0.00070778 | -9.4573e-05 | 5.1542e-06 |
| 11 | -65.1777 | 0.0078363 | -0.019295 | 0.016697 | -0.014192 | 0.0095814 | -0.0039372 | 0.00093677 | -0.0001199 | 6.4052e-06 |
| 12 | -6.4493 | 0.0077934 | 0.00013618 | 0.011121 | -0.01597 | 0.010097 | -0.0035215 | 0.00069197 | -7.1049e-05 | 2.9192e-06 |
| 13 | -0.2371 | -0.0060225 | 0.030172 | -0.017072 | 0.0019868 | 0.0023503 | -0.0012637 | 0.0002735 | -2.7609e-05 | 1.0426e-06 |
| 14 | 99 | -0.022443 | 0.024921 | -0.023897 | 0.01306 | -0.0046845 | 0.0012082 | -0.00022117 | 2.5037e-05 | -1.2662e-06 |
| 15 | 51.6949 | -0.010959 | -0.0024921 | -3.2314e-05 | 0.00024309 | -8.6974e-05 | 3.3838e-05 | -9.5998e-06 | 1.3255e-06 | -6.7114e-08 |
| 16 | -61.1457 | -0.011083 | -0.0055185 | 0.0016359 | -0.00076353 | 0.0003268 | -7.5264e-05 | 8.4435e-06 | -3.8361e-07 | 2.602e-09 |
| 17 | 30.2046 | 0.0017947 | -0.0061342 | 0.00197 | -0.00027193 | 2.3637e-06 | 3.6994e-06 | -4.2315e-07 | 1.8973e-08 | -3.0766e-10 |
| 18 | 0.3957 | 0.019747 | -0.018241 | 0.0063781 | -0.0010756 | 6.0532e-05 | 6.0859e-06 | -1.1145e-06 | 6.2218e-08 | -1.24e-09 |
| 19 | 0.9644 | 0.028766 | -0.017717 | 0.0054804 | -0.0010395 | 0.00012386 | -9.2235e-06 | 4.1455e-07 | -1.0223e-08 | 1.0547e-10 |
| 20 | -1.9744 | 0.011155 | -0.0040561 | 0.00080681 | -8.907e-05 | 6.1577e-06 | -2.7689e-07 | 7.9132e-09 | -1.3058e-10 | 9.4376e-13 |
| 21 | 11.5874 | -0.0086814 | 0.00078977 | -1.3652e-05 | -7.706e-06 | 1.0243e-06 | -6.001e-08 | 1.844e-09 | -2.8618e-11 | 1.7335e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.42 | mm | 0.15 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 7.293 mm and the patent prints 7.42. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
