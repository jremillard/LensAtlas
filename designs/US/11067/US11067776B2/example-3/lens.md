# Projection lens with an image inside, 18 elements, 1 mm, f/1.6

- lens: US11067776B2/example-3
- source: US11067776B2
- example: Example 3, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.6
- half_field_deg: 70.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 18 elements with 6 aspheric surfaces. The
focal length is 1 mm at f/1.6, with a half field of 70.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 114.9972 from surface 1.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.7726 | 0.7956 | 1.53158 / 55.08 | asphere |
| 2 | -8.1387 | 3.4258 | air | asphere |
| 3 | 15.8263 | 0.3857 | 1.834 / 37.16 |  |
| 4 | 4.5501 | 1.9947 | air |  |
| 5 | 15.6568 | 0.2652 | 1.83481 / 42.72 |  |
| 6 | 4.0566 | 5.4517 | air |  |
| 7 | -7.0702 | 2.3964 | 1.62041 / 60.29 |  |
| 8 | -14.8873 | 0.458 | air |  |
| 9 | -67.3272 | 1.8467 | 1.5168 / 64.20 |  |
| 10 | -7.0808 | 0.4782 | air |  |
| 11 | 13.1201 | 0.8028 | 1.80518 / 25.46 |  |
| 12 | 54.4079 | 10.234 | air |  |
| 13 | 11.9969 | 3.0859 | 1.60311 / 60.64 |  |
| 14 | -6.9321 | 0.2917 | 1.80518 / 25.46 |  |
| 15 | 6.9321 | 3.7585 | 1.497 / 81.61 |  |
| 16 | -9.2565 | 0.1205 | air |  |
| 17 | -11.7987 | 1.0126 | 1.51007 / 56.24 | asphere |
| 18 | -6.3553 | 14.7616 | air | asphere |
| 19 | 35.9863 | 2.5868 | 1.5168 / 64.20 |  |
| 20 | -16.4946 | 11.2634 | air |  |
| 21 | -6.8825 | 0.9643 | 1.51007 / 56.24 | asphere |
| 22 | -6.4239 | 4.354 | air | asphere |
| 23 | 15.8275 | 2.852 | 1.8061 / 40.95 |  |
| 24 | -7.7545 | 0.393 | 1.80518 / 25.46 |  |
| 25 | -21.4583 | 4.2768 | air |  |
| 26 | infinity | 0.7522 | air | stop |
| 27 | -4.8325 | 0.2869 | 1.84667 / 23.79 |  |
| 28 | 12.7454 | 0.0702 | air |  |
| 29 | 20.992 | 1.1934 | 1.48749 / 70.44 |  |
| 30 | -5.8836 | 2.394 | air |  |
| 31 | infinity | 1.7455 | 1.48749 / 70.44 |  |
| 32 | -6.0929 | 0.0482 | air |  |
| 33 | 9.8851 | 1.3139 | 1.80518 / 25.46 |  |
| 34 | infinity | 2.1091 | air |  |
| 35 | infinity | 7.2369 | 1.5168 / 64.20 | plane plate |
| 36 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.538259329 | 3.770581096924E-02 | 1.160117392383E-03 | -2.074102252012E-03 | 1.775704600058E-04 | 4.092553270447E-05 | -6.177968646157E-06 | -4.472801754792E-07 | 1.12185742825E-07 | 1.36642122168E-09 | -1.175170527237E-09 | 2.133903037947E-11 | 7.282474698598E-12 | -2.685946777642E-13 | -2.482827537584E-14 | 1.260524657243E-15 | 3.422152430348E-17 | -2.261884336093E-18 | 9.532905654905E-21 |
| 2 | -3.53022603 | 4.60568742648E-02 | -1.627009075949E-02 | 1.015901712329E-02 | -3.890262945145E-03 | 6.674188724526E-04 | -2.104870755764E-05 | -8.419347323476E-06 | 1.034154663542E-06 | -6.215917432548E-08 | 1.07420152363E-08 | -5.203778044723E-10 | -1.678245293545E-10 | 2.082346470712E-12 | 5.44213242567E-12 | -7.629836353397E-13 | 4.359551801919E-14 | -1.036661772777E-15 | 5.340924364173E-18 |
| 17 | -5.179491334 | 0 | -2.33621682563E-05 | 9.150367359777E-05 | 1.099556310415E-04 | -1.912551318796E-04 | 3.655199651742E-05 | 2.423255278548E-05 | -7.874619032768E-06 | -1.421969939099E-06 | 6.576376740679E-07 | 4.395078076727E-08 | -3.002192061234E-08 | -6.655405545665E-10 | 7.998864049358E-10 | 2.993677908663E-12 | -1.189142273227E-11 | 1.940188426131E-14 | 7.774435111728E-14 |
| 18 | -0.278113485 | 0 | 6.009116126546E-04 | 8.396762543868E-04 | -1.523569837803E-04 | -1.488802357629E-04 | 3.599536114852E-05 | 1.751465792402E-05 | -4.800860614812E-06 | -1.315997311554E-06 | 3.755878497432E-07 | 6.277374089347E-08 | -1.784700439409E-08 | -1.850574123998E-09 | 5.129896022972E-10 | 3.077646590605E-11 | -8.264055774684E-12 | -2.206226928963E-13 | 5.749140254064E-14 |
| 21 | -0.025833227 | 0 | 9.219582450107E-04 | 2.63797660315E-04 | -1.975243126524E-05 | -2.281220591856E-05 | 5.588330580994E-06 | -3.471765525694E-07 | -1.693686932711E-07 | 1.414333743274E-07 | -2.474530960126E-08 | -8.143844930144E-09 | 2.309426886774E-09 | 2.107372461948E-10 | -8.268915569418E-11 | -2.515739916335E-12 | 1.405995895124E-12 | 1.050754767134E-14 | -9.499685137065E-15 |
| 22 | -0.026463621 | 0 | 9.683459492818E-04 | 2.659232812473E-05 | 8.40944545937E-05 | -9.382649725204E-06 | -1.708554935382E-05 | 4.090528293959E-06 | 1.256896330225E-06 | -4.442905604476E-07 | -4.239987690222E-08 | 2.354849439911E-08 | 4.180255781634E-10 | -6.803957862847E-10 | 1.351870040228E-11 | 1.032363681867E-11 | -4.146778866129E-13 | -6.461131996054E-14 | 3.325643773021E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 1 | mm | 0.004 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
